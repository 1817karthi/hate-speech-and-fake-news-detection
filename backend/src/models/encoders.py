from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List

import torch
from transformers import AutoModel, AutoTokenizer
import yaml


@dataclass
class EncoderConfig:
    model_name: str
    max_length: int = 256
    gradient_checkpointing: bool = True
    mixed_precision: bool = True


def load_encoder_config(config_path: str | Path = "configs/model_backbone.yaml") -> EncoderConfig:
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    model_name = cfg.get("model_name", "roberta-large")
    return EncoderConfig(
        model_name=model_name,
        max_length=int(cfg.get("max_length", 256)),
        gradient_checkpointing=bool(cfg.get("gradient_checkpointing", True)),
        mixed_precision=bool(cfg.get("mixed_precision", True)),
    )


class TransformerEncoder:
    """
    Thin wrapper over HuggingFace transformer models to produce sentence embeddings.
    """

    def __init__(self, config: EncoderConfig):
        self.config = config
        self.tokenizer = AutoTokenizer.from_pretrained(config.model_name)
        self.model = AutoModel.from_pretrained(config.model_name)
        if config.gradient_checkpointing and hasattr(self.model, "gradient_checkpointing_enable"):
            self.model.gradient_checkpointing_enable()

    def encode(self, texts: List[str], device: torch.device | None = None) -> torch.Tensor:
        if device is None:
            device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model.to(device)
        self.model.eval()

        enc = self.tokenizer(
            texts,
            padding=True,
            truncation=True,
            max_length=self.config.max_length,
            return_tensors="pt",
        ).to(device)

        with torch.no_grad():
            outputs = self.model(**enc)
            if hasattr(outputs, "pooler_output") and outputs.pooler_output is not None:
                sent_emb = outputs.pooler_output
            else:
                last_hidden = outputs.last_hidden_state
                mask = enc["attention_mask"].unsqueeze(-1)
                sent_emb = (last_hidden * mask).sum(dim=1) / mask.sum(dim=1).clamp(min=1e-6)

        return sent_emb

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

import torch
from transformers import AutoModel, AutoTokenizer
import yaml


@dataclass
class EncoderConfig:
    model_name: str
    max_length: int = 256
    gradient_checkpointing: bool = True
    mixed_precision: bool = True


def load_encoder_config(config_path: str | Path = "configs/model_backbone.yaml") -> EncoderConfig:
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    model_name = cfg.get("model_name", "roberta-large")
    return EncoderConfig(
        model_name=model_name,
        max_length=int(cfg.get("max_length", 256)),
        gradient_checkpointing=bool(cfg.get("gradient_checkpointing", True)),
        mixed_precision=bool(cfg.get("mixed_precision", True)),
    )


class TransformerEncoder:
    """
    Thin wrapper over HuggingFace transformer models to produce sentence embeddings.
    """

    def __init__(self, config: EncoderConfig):
        self.config = config
        self.tokenizer = AutoTokenizer.from_pretrained(config.model_name)
        self.model = AutoModel.from_pretrained(config.model_name)
        if config.gradient_checkpointing and hasattr(self.model, "gradient_checkpointing_enable"):
            self.model.gradient_checkpointing_enable()

    def encode(
        self,
        texts: List[str],
        device: torch.device | None = None,
    ) -> torch.Tensor:
        """
        Encode a batch of texts into sentence embeddings using CLS token or mean pooling.
        """
        if device is None:
            device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model.to(device)
        self.model.eval()

        enc = self.tokenizer(
            texts,
            padding=True,
            truncation=True,
            max_length=self.config.max_length,
            return_tensors="pt",
        ).to(device)

        with torch.no_grad():
            outputs = self.model(**enc)
            # Use CLS token or mean pooling depending on model architecture
            if hasattr(outputs, "pooler_output") and outputs.pooler_output is not None:
                sent_emb = outputs.pooler_output
            else:
                last_hidden = outputs.last_hidden_state  # (B, T, H)
                mask = enc["attention_mask"].unsqueeze(-1)  # (B, T, 1)
                sent_emb = (last_hidden * mask).sum(dim=1) / mask.sum(dim=1).clamp(min=1e-6)

        return sent_emb


