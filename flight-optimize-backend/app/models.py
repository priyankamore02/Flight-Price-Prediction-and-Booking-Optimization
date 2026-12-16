from typing import List, Optional, Dict, Any
from pydantic import BaseModel


class OptimizeRequest(BaseModel):
    source: str
    destination: str
    airline: Optional[str] = None
    departure_date: Optional[str] = None
    max_days: int = 60


class MethodResult(BaseModel):
    best_day: int
    best_price: float
    runtime_ms: float


class OptimizeResponse(BaseModel):
    prices: List[float]
    greedy: MethodResult
    simulated_annealing: MethodResult
    meta: Dict[str, Any]
