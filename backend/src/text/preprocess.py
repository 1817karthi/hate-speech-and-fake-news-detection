from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Union

import emoji as emoji_lib
import spacy

_URL_RE = re.compile(r"https?://\\S+|www\\.\\S+")
_MENTION_RE = re.compile(r"@[A-Za-z0-9_]+")
_HASHTAG_RE = re.compile(r"#(\\w+)")


def _load_slang_map(path: Path) -> Dict[str, str]:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


@dataclass
class PreprocessorConfig:
    slang_map_path: Path
    language: str = "en"
    lowercase: bool = True


class Preprocessor:
    """
    Text preprocessing pipeline shared between training and inference.
    """

    def __init__(self, config: PreprocessorConfig):
        self.config = config
        self.slang_map = _load_slang_map(config.slang_map_path)
        # Lazy-load spaCy model
        try:
            self._nlp = spacy.load(f"{config.language}_core_web_sm")
        except OSError:
            # If model is missing, require the user to download it explicitly
            raise RuntimeError(
                f"spaCy model for language '{config.language}' not found. "
                f"Install it with: python -m spacy download {config.language}_core_web_sm"
            )

    def _normalize_slang(self, text: str) -> str:
        tokens = text.split()
        normalized: List[str] = []
        for tok in tokens:
            key = tok.lower()
            normalized.append(self.slang_map.get(key, tok))
        return " ".join(normalized)

    def _lemmatize(self, text: str) -> str:
        doc = self._nlp(text)
        return " ".join(token.lemma_ for token in doc)

    def transform(
        self, text: Union[str, Iterable[str]]
    ) -> Union[str, List[str]]:
        if isinstance(text, str):
            return self._transform_one(text)
        return [self._transform_one(t) for t in text]

    def _transform_one(self, text: str) -> str:
        # Lowercase
        if self.config.lowercase:
            text = text.lower()

        # Remove URLs and mentions
        text = _URL_RE.sub(" ", text)
        text = _MENTION_RE.sub(" ", text)

        # Convert emoji to text
        text = emoji_lib.demojize(text, delimiters=(" ", " "))

        # Keep hashtags but strip '#', store tags if needed for graph later
        hashtags = _HASHTAG_RE.findall(text)
        for tag in hashtags:
            text = text.replace(f"#{tag}", tag)

        # Slang normalization
        text = self._normalize_slang(text)

        # Lemmatization
        text = self._lemmatize(text)

        # Normalize whitespace
        text = " ".join(text.split())
        return text


def create_default_preprocessor(project_root: Optional[Path] = None) -> Preprocessor:
    if project_root is None:
        project_root = Path(__file__).resolve().parents[2]
    slang_path = project_root / "configs" / "slang_map.json"
    cfg = PreprocessorConfig(slang_map_path=slang_path)
    return Preprocessor(cfg)


