from __future__ import annotations

from typing import Dict, Tuple

import torch
from torch import nn


class FocalLoss(nn.Module):
    def __init__(self, gamma: float = 2.0, alpha: float | None = None, reduction: str = "mean"):
        super().__init__()
        self.gamma = gamma
        self.alpha = alpha
        self.reduction = reduction
        self.ce = nn.CrossEntropyLoss(reduction="none")

    def forward(self, logits: torch.Tensor, targets: torch.Tensor) -> torch.Tensor:
        mask = targets != -1
        if not mask.any():
            return torch.tensor(0.0, device=logits.device, requires_grad=True)

        logits = logits[mask]
        targets = targets[mask]
        ce_loss = self.ce(logits, targets)
        pt = torch.exp(-ce_loss)
        focal = ((1 - pt) ** self.gamma) * ce_loss
        if self.alpha is not None:
            alpha_t = torch.where(targets == 1, self.alpha, 1 - self.alpha)
            focal = alpha_t * focal
        if self.reduction == "mean":
            return focal.mean()
        if self.reduction == "sum":
            return focal.sum()
        return focal


def multitask_loss(
    hate_logits: torch.Tensor,
    hate_targets: torch.Tensor,
    fake_logits: torch.Tensor,
    fake_targets: torch.Tensor,
    hate_weight: float = 1.0,
    fake_weight: float = 1.0,
    gamma: float = 2.0,
) -> Tuple[torch.Tensor, Dict[str, float]]:
    focal = FocalLoss(gamma=gamma)
    hate_loss = focal(hate_logits, hate_targets)
    fake_loss = focal(fake_logits, fake_targets)
    total = hate_weight * hate_loss + fake_weight * fake_loss
    return total, {
        "hate_loss": float(hate_loss.detach().cpu()),
        "fake_loss": float(fake_loss.detach().cpu()),
        "total_loss": float(total.detach().cpu()),
    }

from __future__ import annotations

from typing import Dict, Tuple

import torch
from torch import nn


class FocalLoss(nn.Module):
    def __init__(self, gamma: float = 2.0, alpha: float | None = None, reduction: str = "mean"):
        super().__init__()
        self.gamma = gamma
        self.alpha = alpha
        self.reduction = reduction
        self.ce = nn.CrossEntropyLoss(reduction="none")

    def forward(self, logits: torch.Tensor, targets: torch.Tensor) -> torch.Tensor:
        # Filter ignore index (-1)
        mask = targets != -1
        if not mask.any():
            return torch.tensor(0.0, device=logits.device, requires_grad=True)

        logits = logits[mask]
        targets = targets[mask]
        ce_loss = self.ce(logits, targets)
        pt = torch.exp(-ce_loss)
        focal = ((1 - pt) ** self.gamma) * ce_loss
        if self.alpha is not None:
            alpha_t = torch.where(targets == 1, self.alpha, 1 - self.alpha)
            focal = alpha_t * focal
        if self.reduction == "mean":
            return focal.mean()
        if self.reduction == "sum":
            return focal.sum()
        return focal


def multitask_loss(
    hate_logits: torch.Tensor,
    hate_targets: torch.Tensor,
    fake_logits: torch.Tensor,
    fake_targets: torch.Tensor,
    hate_weight: float = 1.0,
    fake_weight: float = 1.0,
    gamma: float = 2.0,
) -> Tuple[torch.Tensor, Dict[str, float]]:
    focal = FocalLoss(gamma=gamma)
    hate_loss = focal(hate_logits, hate_targets)
    fake_loss = focal(fake_logits, fake_targets)
    total = hate_weight * hate_loss + fake_weight * fake_loss
    return total, {
        "hate_loss": float(hate_loss.detach().cpu()),
        "fake_loss": float(fake_loss.detach().cpu()),
        "total_loss": float(total.detach().cpu()),
    }


