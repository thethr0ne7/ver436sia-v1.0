from typing import Any, Dict, List
from pydantic import BaseModel, Field

class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=100000)

class FragmentResult(BaseModel):
    fragment_id: str
    text: str
    trajectory: str
    basis: str
    confidence: str
    is_disputed_candidate: bool = False

class DecisionCard(BaseModel):
    narrative: str
    question: str
    interpretation: str
    action: str

class AnalyzeResponse(BaseModel):
    fragments: List[FragmentResult]
    decision_cards: List[DecisionCard]
    summary: Dict[str, Any]
