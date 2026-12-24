from typing import List, Optional, Dict, Any, Literal
from pydantic import BaseModel, Field


class OptimizeRequest(BaseModel):
    source: Literal["Delhi"]
    destination: Literal["Mumbai", "Bangalore"]
    airline: Literal[
        "AirAsia", "Air_India", "GO_FIRST",
        "Indigo", "SpiceJet", "Vistara"
    ] = "Indigo"
    departure_date: Optional[str] = None
    max_days: int = Field(default=30, ge=10, le=49)


class MethodResult(BaseModel):
    best_day: int
    best_price: float
    runtime_ms: float


class OptimizeResponse(BaseModel):
    prices: List[float]
    greedy: MethodResult
    simulated_annealing: MethodResult
    meta: Dict[str, Any]
