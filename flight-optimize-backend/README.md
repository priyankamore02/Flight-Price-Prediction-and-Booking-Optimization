# Flight Optimize Backend (FastAPI)

Backend service for Web-Based Flight Price Prediction and Optimal Booking Window Optimization.

## Setup (Windows)

```bash
cd flight-optimize-backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Then open http://127.0.0.1:8000/docs to test the API.
```
