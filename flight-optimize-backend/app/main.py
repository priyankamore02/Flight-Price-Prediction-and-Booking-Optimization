from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models import OptimizeRequest, OptimizeResponse
from app.optimizer import greedy_search, simulated_annealing
from app.ml_model import predict_price   # <-- NEW IMPORT


app = FastAPI(
    title="Flight Price Optimizer",
    description="Backend for Web-Based Flight Price Prediction and Optimal Booking Window Optimization",
    version="1.0.0",
)

# CORS configuration (adjust origins if needed)
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/optimize", response_model=OptimizeResponse)
def optimize(request: OptimizeRequest):
    """Main optimization endpoint.

    - Predicts real prices using trained ML model
    - Builds a price curve for days_left = 1..max_days
    - Runs Greedy + Simulated Annealing
    """    

    prices = []

    # Build price curve from ML model
    for day_left in range(1, request.max_days + 1):
        price = predict_price({
            "airline": request.airline,
            "source_city": request.source,
            "departure_time": "Morning",    # defaults for now
            "stops": 0,
            "arrival_time": "Evening",
            "destination_city": request.destination,
            "class": "Economy",
            "duration": 2.0,
            "days_left": day_left
        })
        prices.append(round(price, 2))

    # Optimization
    greedy_result = greedy_search(prices)
    sa_result = simulated_annealing(prices)

    meta = {
        "source": request.source,
        "destination": request.destination,
        "airline": request.airline,
        "departure_date": request.departure_date,
        "max_days": request.max_days,
    }

    return OptimizeResponse(
        prices=prices,
        greedy=greedy_result,
        simulated_annealing=sa_result,
        meta=meta,
    )
