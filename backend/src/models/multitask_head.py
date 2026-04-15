from __future__ import annotations

from dataclasses import dataclass

import torch
from torch import nn


@dataclass
class MultiTaskConfig:
    input_dim: int
    hidden_dim: int = 256
    dropout: float = 0.4


class MultiTaskHead(nn.Module):
    """
    Shared post embedding -> two binary classifiers (hate / fake).
    """

    def __init__(self, cfg: MultiTaskConfig):
        super().__init__()
        self.shared = nn.Sequential(
            nn.Linear(cfg.input_dim, cfg.hidden_dim),
            nn.ReLU(),
            nn.Dropout(cfg.dropout),
        )
        self.hate_head = nn.Linear(cfg.hidden_dim, 2)
        self.fake_head = nn.Linear(cfg.hidden_dim, 2)

    def forward(self, post_embeddings: torch.Tensor):
        z = self.shared(post_embeddings)
        hate_logits = self.hate_head(z)
        fake_logits = self.fake_head(z)
        return hate_logits, fake_logits

from __future__ import annotations

from dataclasses import dataclass

import torch
from torch import nn


@dataclass
class MultiTaskConfig:
    input_dim: int
    hidden_dim: int = 256
    dropout: float = 0.4


class MultiTaskHead(nn.Module):
    """
    Shared post embedding -> two binary classifiers (hate / fake).
    """

    def __init__(self, cfg: MultiTaskConfig):
        super().__init__()
        self.shared = nn.Sequential(
            nn.Linear(cfg.input_dim, cfg.hidden_dim),
            nn.ReLU(),
            nn.Dropout(cfg.dropout),
        )
        self.hate_head = nn.Linear(cfg.hidden_dim, 2)
        self.fake_head = nn.Linear(cfg.hidden_dim, 2)

    def forward(self, post_embeddings: torch.Tensor):
        z = self.shared(post_embeddings)
        hate_logits = self.hate_head(z)
        fake_logits = self.fake_head(z)
        return hate_logits, fake_logits


