from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import torch
from torch.utils.data import DataLoader
import yaml
import pandas as pd
from torch_geometric.data import HeteroData

from backend.src.data.dataloaders import create_dataloader_from_ids
from backend.src.graph.build_graph import load_graph_config
from backend.src.models.gat import HeteroGAT, GATConfig
from backend.src.models.multitask_head import MultiTaskHead, MultiTaskConfig
from backend.src.models.losses import multitask_loss
from backend.src.training.optim import create_optimizer_and_scheduler


def _load_train_config(path: Path) -> Dict:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def train_epoch(
    gat: HeteroGAT,
    head: MultiTaskHead,
    graph: HeteroData,
    loader: DataLoader,
    optimizer,
    scheduler,
    device: torch.device,
) -> Dict[str, float]:
    gat.train()
    head.train()
    total_loss = 0.0
    n_steps = 0

    graph = graph.to(device)
    for batch in loader:
        optimizer.zero_grad()
        hate_targets = batch["hate_label"].to(device)
        fake_targets = batch["fake_label"].to(device)

        post_embeddings = gat(graph.x_dict, graph.edge_index_dict)
        # assume batch order aligns with post node order via ids elsewhere
        logits_hate, logits_fake = head(post_embeddings[: hate_targets.size(0)])
        loss, _ = multitask_loss(
            logits_hate, hate_targets, logits_fake, fake_targets
        )
        loss.backward()
        optimizer.step()
        scheduler.step()

        total_loss += float(loss.detach().cpu())
        n_steps += 1

    return {"train_loss": total_loss / max(1, n_steps)}


def train_main() -> None:
    project_root = Path(__file__).resolve().parents[2]
    cfg_path = project_root / "configs" / "train.yaml"
    cfg = _load_train_config(cfg_path)

    device = torch.device(cfg.get("device", "cuda" if torch.cuda.is_available() else "cpu"))

    data_path = project_root / "data" / "processed" / "unified_dataset.parquet"
    splits_dir = project_root / "data" / "splits"
    train_ids = (splits_dir / "train_ids.jsonl").read_text(encoding="utf-8").splitlines()

    loader, encoder = create_dataloader_from_ids(
        data_path=data_path,
        ids=train_ids,
        batch_size=cfg.get("batch_size", 8),
        shuffle=True,
    )

    gcfg = load_graph_config(project_root / "configs" / "graph.yaml")
    graph_obj = torch.load(gcfg.graph_artifacts, map_location="cpu")
    graph: HeteroData = graph_obj["data"]

    gat_cfg = GATConfig(in_dim=graph["post"].x.size(1))
    gat = HeteroGAT(graph.metadata(), gat_cfg).to(device)
    head_cfg = MultiTaskConfig(input_dim=gat_cfg.out_dim)
    head = MultiTaskHead(head_cfg).to(device)

    num_training_steps = len(loader) * cfg.get("epochs", 3)
    optimizer, scheduler = create_optimizer_and_scheduler(
        model=torch.nn.Sequential(gat, head),
        learning_rate=cfg.get("learning_rate", 2e-5),
        weight_decay=cfg.get("weight_decay", 0.01),
        num_training_steps=num_training_steps,
        num_warmup_steps=cfg.get("warmup_steps", 100),
    )

    for epoch in range(cfg.get("epochs", 3)):
        metrics = train_epoch(
            gat, head, graph, loader, optimizer, scheduler, device
        )
        print(f"Epoch {epoch+1}: {metrics}")

    # Save checkpoint
    models_dir = project_root / "models"
    models_dir.mkdir(parents=True, exist_ok=True)
    torch.save(
        {"gat": gat.state_dict(), "head": head.state_dict()},
        models_dir / "multitask_checkpoint.pt",
    )


if __name__ == "__main__":
    train_main()


