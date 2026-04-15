from __future__ import annotations

from dataclasses import dataclass

from torch import nn
from torch_geometric.nn import GATConv, HeteroConv


@dataclass
class GATConfig:
    in_dim: int
    hidden_dim: int = 256
    out_dim: int = 256
    num_layers: int = 2
    heads: int = 8
    dropout: float = 0.4


class HeteroGAT(nn.Module):
    """
    Simple heterogeneous GAT over graph relations.
    Focuses on propagating information for 'post' nodes.
    """

    def __init__(self, metadata, cfg: GATConfig):
        super().__init__()
        self.metadata = metadata
        self.cfg = cfg

        layers = []
        in_channels = cfg.in_dim
        for _ in range(cfg.num_layers):
            convs = {}
            for src, rel, dst in metadata[1]:
                convs[(src, rel, dst)] = GATConv(
                    in_channels=in_channels,
                    out_channels=cfg.hidden_dim,
                    heads=cfg.heads,
                    dropout=cfg.dropout,
                    add_self_loops=False,
                )
            layers.append(HeteroConv(convs, aggr="mean"))
            in_channels = cfg.hidden_dim * cfg.heads

        self.layers = nn.ModuleList(layers)
        self.proj_post = nn.Linear(in_channels, cfg.out_dim)
        self.dropout = nn.Dropout(cfg.dropout)
        self.act = nn.LeakyReLU(0.2)

    def forward(self, x_dict, edge_index_dict):
        out_dict = x_dict
        for layer in self.layers:
            out_dict = layer(out_dict, edge_index_dict)
            out_dict = {k: self.act(v) for k, v in out_dict.items()}
            out_dict = {k: self.dropout(v) for k, v in out_dict.items()}

        post_x = out_dict["post"]
        post_x = self.proj_post(post_x)
        return post_x

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

import torch
from torch import nn
from torch_geometric.nn import GATConv, HeteroConv


@dataclass
class GATConfig:
    in_dim: int
    hidden_dim: int = 256
    out_dim: int = 256
    num_layers: int = 2
    heads: int = 8
    dropout: float = 0.4


class HeteroGAT(nn.Module):
    """
    Simple heterogeneous GAT over the graph built in backend/src/graph/build_graph.py.
    Focuses on propagating information for 'post' nodes.
    """

    def __init__(self, metadata, cfg: GATConfig):
        super().__init__()
        self.metadata = metadata
        self.cfg = cfg

        # Build per-edge-type GATs for each layer
        layers = []
        in_channels = cfg.in_dim
        for layer_idx in range(cfg.num_layers):
            convs = {}
            for src, rel, dst in metadata[1]:
                convs[(src, rel, dst)] = GATConv(
                    in_channels=in_channels,
                    out_channels=cfg.hidden_dim,
                    heads=cfg.heads,
                    dropout=cfg.dropout,
                    add_self_loops=False,
                )
            layers.append(HeteroConv(convs, aggr="mean"))
            in_channels = cfg.hidden_dim * cfg.heads

        self.layers = nn.ModuleList(layers)
        self.proj_post = nn.Linear(in_channels, cfg.out_dim)
        self.dropout = nn.Dropout(cfg.dropout)
        self.act = nn.LeakyReLU(0.2)

    def forward(self, x_dict, edge_index_dict):
        out_dict = x_dict
        for layer in self.layers:
            out_dict = layer(out_dict, edge_index_dict)
            out_dict = {k: self.act(v) for k, v in out_dict.items()}
            out_dict = {k: self.dropout(v) for k, v in out_dict.items()}

        post_x = out_dict["post"]
        post_x = self.proj_post(post_x)
        return post_x


