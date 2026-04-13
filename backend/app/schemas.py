from typing import List, Optional

from pydantic import BaseModel


class PredictRequest(BaseModel):
    texts: List[str]


class Explanation(BaseModel):
    important_tokens: List[str] = []
    neighbors: List[str] = []


class PredictionItem(BaseModel):
    text: str
    hate_prob: float
    fake_prob: float
    hate_label: int
    fake_label: int
    explanation: Optional[Explanation] = None


class PredictResponse(BaseModel):
    results: List[PredictionItem]


