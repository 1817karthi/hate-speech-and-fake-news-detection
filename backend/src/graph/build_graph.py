from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

import torch
from torch_geometric.data import HeteroData
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd
import yaml

from backend.src.models.encoders import TransformerEncoder, load_encoder_config
from backend.src.text.preprocess import create_default_preprocessor


@dataclass
class GraphConfig:
    cosine_threshold: float
    max_neighbors_per_post: int
    unified_dataset: Path
    graph_artifacts: Path


def load_graph_config(config_path: str | Path = "configs/graph.yaml") -> GraphConfig:
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    sim = cfg["similarity"]
    paths = cfg["paths"]
    return GraphConfig(
        cosine_threshold=float(sim["cosine_threshold"]),
        max_neighbors_per_post=int(sim["max_neighbors_per_post"]),
        unified_dataset=Path(paths["unified_dataset"]),
        graph_artifacts=Path(paths["graph_artifacts"]),
    )


def encode_posts(df: pd.DataFrame, encoder: TransformerEncoder) -> torch.Tensor:
    preprocessor = create_default_preprocessor()
    texts = [preprocessor.transform(str(t)) for t in df["text"].tolist()]
    # Encode in batches to avoid OOM
    batch_size = 64
    embs: List[torch.Tensor] = []
    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        embs.append(encoder.encode(batch).cpu())
    return torch.cat(embs, dim=0)


def build_post_similarity_edges(
    embeddings: torch.Tensor,
    cfg: GraphConfig,
) -> List[Tuple[int, int]]:
    """
    Very simple dense cosine similarity + threshold.
    For large datasets you should replace this with ANN (e.g., FAISS).
    """
    embs = embeddings.numpy()
    sim_mat = cosine_similarity(embs)
    n = sim_mat.shape[0]
    edges: List[Tuple[int, int]] = []
    for i in range(n):
        sims = sim_mat[i]
        # get candidates above threshold, excluding self
        idxs = [
            j for j, s in enumerate(sims)
            if j != i and s >= cfg.cosine_threshold
        ]
        if len(idxs) > cfg.max_neighbors_per_post:
            # keep top-k
            idxs = sorted(idxs, key=lambda j: sims[j], reverse=True)[: cfg.max_neighbors_per_post]
        for j in idxs:
            edges.append((i, j))
    return edges


def build_graph(config_path: str | Path = "configs/graph.yaml") -> HeteroData:
    cfg = load_graph_config(config_path)
    df = pd.read_parquet(cfg.unified_dataset)

    # Index mapping for posts
    post_ids = df["id"].tolist()
    post_index = {pid: i for i, pid in enumerate(post_ids)}

    # Encode posts
    enc_cfg = load_encoder_config()
    encoder = TransformerEncoder(enc_cfg)
    post_embs = encode_posts(df, encoder)

    data = HeteroData()
    data["post"].x = post_embs

    # Simple hashtag extraction (from preprocessed text you might keep separately)
    df["hashtags"] = df["text"].str.findall(r"#(\\w+)")
    hashtag_to_idx: Dict[str, int] = {}
    post_hashtag_src: List[int] = []
    post_hashtag_dst: List[int] = []

    for pid, tags in zip(post_ids, df["hashtags"].tolist()):
        p_idx = post_index[pid]
        for tag in tags:
            if tag not in hashtag_to_idx:
                hashtag_to_idx[tag] = len(hashtag_to_idx)
            h_idx = hashtag_to_idx[tag]
            post_hashtag_src.append(p_idx)
            post_hashtag_dst.append(h_idx)

    if hashtag_to_idx:
        n_hashtags = len(hashtag_to_idx)
        data["hashtag"].x = torch.randn(n_hashtags, 64)  # learnable init later
        data["post", "hashtag", "has"] = {
            "edge_index": torch.tensor(
                [post_hashtag_src, post_hashtag_dst], dtype=torch.long
            )
        }

    # Post-post semantic similarity edges
    post_edges = build_post_similarity_edges(post_embs, cfg)
    if post_edges:
        src, dst = zip(*post_edges)
        data["post", "similar", "post"].edge_index = torch.tensor(
            [list(src), list(dst)], dtype=torch.long
        )

    # Save artifacts
    cfg.graph_artifacts.parent.mkdir(parents=True, exist_ok=True)
    torch.save(
        {
            "data": data,
            "post_ids": post_ids,
            "hashtag_to_idx": hashtag_to_idx,
        },
        cfg.graph_artifacts,
    )
    return data


if __name__ == "__main__":
    g = build_graph()
    print(g)


