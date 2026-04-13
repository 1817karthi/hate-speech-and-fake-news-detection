from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass
class ExplanationPayload:
  important_tokens: List[str]
  neighbors: List[str]


def simple_explanation(text: str) -> ExplanationPayload:
  # Placeholder: keyword-based explanation stub
  tokens = text.split()
  important = sorted(set(tokens), key=lambda t: -len(t))[:5]
  return ExplanationPayload(important_tokens=important, neighbors=[])


