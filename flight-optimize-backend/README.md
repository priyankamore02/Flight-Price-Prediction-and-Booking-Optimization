# Flight Optimization Backend (FastAPI)

## Overview

The backend provides machine learning-based flight price prediction
and booking window optimization through a REST API built with FastAPI.

It uses Random Forest Regression to predict flight prices and
Greedy Search and Simulated Annealing to identify potential
cost-saving booking days.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Pydantic

## Dataset Setup

The flight pricing dataset is not included in this repository
because its redistribution license is pending verification.

Before training the model, create a folder named `data` inside
the backend directory and place the required dataset in it.

The expected dataset path is:

```text
flight-optimize-backend/data/flight_price.csv
```

## Installation and Setup (Windows)

### 1. Navigate to the Backend Directory

Open Command Prompt from the main project directory.

```bash
cd flight-optimize-backend
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Train the Machine Learning Model

Ensure the dataset is available in the required location before
running the training script.

```bash
python train_model.py
```

The training script generates the following model file:

```text
price_model.pkl
```

The trained model is generated locally and is not included
in the GitHub repository.

### 6. Start the FastAPI Server

```bash
uvicorn app.main:app --reload --port 8000
```

The backend server will be available at:

http://localhost:8000

## API Documentation

FastAPI provides interactive API documentation at:

http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Checks backend availability |
| POST | /optimize | Generates price predictions and booking recommendations |

## Optimization Methods

### Greedy Search

Evaluates all predicted prices within the booking window
and identifies the minimum predicted fare.

### Simulated Annealing

Uses a probabilistic search approach to explore neighboring
booking days and identify low-cost booking opportunities.

## Important Notes

- The model must be trained before starting the backend server.
- Predictions are based on historical data, not live flight prices.
- The dataset and trained model are excluded from version control.
- Application testing and model performance verification are pending.

## Project Documentation

For the complete project overview, architecture, methodology,
and frontend setup instructions, refer to the
[main project README](../README.md).
