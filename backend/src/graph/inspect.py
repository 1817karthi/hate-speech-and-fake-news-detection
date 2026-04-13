from __future__ import annotations

from pathlib import Path

import networkx as nx
import torch
from torch_geometric.utils import to_networkx


def load_graph(graph_path: str | Path = "data/graph/graph.pt") -> torch.Tensor:
    obj = torch.load(graph_path, map_location="cpu")
    return obj["data"]


def to_nx(graph_path: str | Path = "data/graph/graph.pt") -> nx.Graph:
    data = load_graph(graph_path)
    # For inspection, convert only the post similarity subgraph
    if ("post", "similar", "post") not in data.edge_types:
        raise ValueError("No post-post similarity edges found in graph.")
    post_data = data["post"]
    edge_index = data["post", "similar", "post"].edge_index
    g = to_networkx(
        {"x": post_data.x, "edge_index": edge_index}, to_undirected=True
    )
    return g


