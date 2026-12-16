# Flight Price Prediction and Booking Optimization

## Project Overview

A full-stack machine learning application designed to predict flight
ticket prices and identify the optimal booking window using Random
Forest Regression, Greedy Search, and Simulated Annealing.

The application combines predictive modeling with optimization
techniques to help users explore estimated airfare trends and
identify potential cost-saving booking opportunities.

This project was developed as part of graduate-level coursework
in Computer Science at the University of Louisville.

## Key Features

- Flight price prediction using Random Forest Regression.
- Predicted airfare analysis across a configurable booking window.
- Booking day optimization using Greedy Search.
- Stochastic optimization using Simulated Annealing.
- Comparison of predicted prices and algorithm execution times.
- Interactive web interface developed using React and TypeScript.
- REST API integration using FastAPI.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Languages | Python, TypeScript |
| Machine Learning | Scikit-learn, Random Forest Regression |
| Data Processing | Pandas, NumPy |
| Optimization | Greedy Search, Simulated Annealing |
| Backend | FastAPI, Uvicorn, Pydantic |
| Frontend | React, Vite, HTML, CSS |
| Model Serialization | Joblib |
| Version Control | Git, GitHub |

## System Architecture

The application consists of three main components:

1. Machine Learning Layer
   - Loads and preprocesses historical flight data.
   - Trains a Random Forest regression model.
   - Generates predicted prices for different booking days.

2. Optimization Layer
   - Evaluates the predicted price curve.
   - Identifies the lowest predicted fare using Greedy Search.
   - Explores alternative solutions using Simulated Annealing.

3. Application Layer
   - Provides REST API endpoints through FastAPI.
   - Accepts user inputs through a React-based interface.
   - Displays booking recommendations and algorithm comparisons.

### Application Workflow

```text
Historical Flight Dataset
          |
          v
Data Preprocessing
          |
          v
Random Forest Regression
          |
          v
Predicted Price Curve
          |
          v
Booking Window Optimization
     /               \
Greedy Search    Simulated Annealing
     \               /
          v
Results Comparison
          |
          v
React User Interface
```

## Machine Learning Methodology

The Random Forest Regression model estimates flight prices using
historical airfare data.

### Input Features

- Airline
- Source city
- Destination city
- Departure time
- Arrival time
- Number of stops
- Flight class
- Flight duration
- Days remaining before departure

### Model Configuration

- Algorithm: Random Forest Regressor
- Number of estimators: 300
- Maximum tree depth: 16
- Training and testing split: 80:20
- Random state: 42
- Categorical encoding: One-Hot Encoding

## Optimization Algorithms

### Greedy Search

Evaluates all predicted prices within the booking window and
selects the day with the minimum predicted fare.

- Deterministic approach.
- Guarantees the global minimum of the supplied price curve.
- Time complexity: O(n).
- Auxiliary space complexity: O(1).

### Simulated Annealing

A probabilistic optimization technique that explores neighboring
booking days and occasionally accepts higher-cost solutions to
escape local minima.

- Uses a temperature-based acceptance probability.
- Gradually reduces temperature through a cooling schedule.
- Demonstrates stochastic optimization.
- Does not guarantee the global minimum in every run.

Both algorithms operate on the same predicted price curve,
allowing comparison of solution quality and execution time.

## Model Performance

The original academic project report recorded the following
Random Forest Regression results:

| Evaluation Metric | Reported Value |
|---|---:|
| Mean Absolute Error (MAE) | 715 |
| Root Mean Square Error (RMSE) | 1,570 |
| R-squared (R²) | 0.82 |

These values are reported academic results and are pending
reproduction using the repository's current dataset and code.

## Project Structure

```text
Flight-Price-Prediction-and-Booking-Optimization/
|
|-- flight-optimize-backend/
|   |-- app/
|   |   |-- __init__.py
|   |   |-- data_loader.py
|   |   |-- main.py
|   |   |-- ml_model.py
|   |   |-- models.py
|   |   |-- optimizer.py
|   |   |-- price_curve.py
|   ├── data/                   # Local folder (not included)
|   |   |-- flight_price.csv # Dataset required for training
|   |-- train_model.py
|   |-- requirements.txt
|   |-- run.bat
|   |-- .gitignore
|   |-- README.md
|
|-- flight-optimizer-frontend/
|   |-- src/
|   |   |-- App.tsx
|   |   |-- main.tsx
|   |   |-- index.css
|   |-- index.html
|   |-- package.json
|   |-- package-lock.json
|   |-- tsconfig.json
|   |-- tsconfig.node.json
|   |-- vite.config.ts
|   |-- .gitignore
|
|-- docs/
|   |-- Flight_Price_Prediction_Project_Report.pdf
|
|-- README.md
```

## Installation and Setup

### Prerequisites

- Python
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/priyankamore02/Flight-Price-Prediction-and-Booking-Optimization.git
cd Flight-Price-Prediction-and-Booking-Optimization
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd flight-optimize-backend
```

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

Train the machine learning model:

```bash
python train_model.py
```

Start the FastAPI backend:

```bash
uvicorn app.main:app --reload --port 8000
```

Backend API:

http://localhost:8000

Interactive API documentation:

http://localhost:8000/docs

### 3. Frontend Setup

Open a separate terminal from the main project directory:

```bash
cd flight-optimizer-frontend
npm ci
npm run dev
```

Open the frontend application in your browser:

http://localhost:5173

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Checks backend availability |
| POST | /optimize | Generates price predictions and booking recommendations |

## Dataset

The project uses historical flight pricing data obtained from
Kaggle, as documented in the original academic report.

The dataset contains airline information, flight routes,
travel duration, booking intervals, flight classes,
and ticket prices.

### Dataset Availability

The dataset is intentionally excluded from this repository
because its redistribution license is pending verification.

Before training the machine learning model:

1. Create a folder named `data` inside `flight-optimize-backend`.
2. Place the required `flight_price.csv` dataset inside it.
3. Run `python train_model.py` from the backend directory.

The required dataset path is:

`flight-optimize-backend/data/flight_price.csv`

The exact dataset source URL and redistribution license
are pending verification.

## Project Documentation

The original academic report includes the problem formulation,
literature review, algorithm design, pseudocode, complexity
analysis, and reported experimental results.

[View Project Report](docs/Flight_Price_Prediction_Project_Report.pdf)

## Limitations

- Predictions are based on historical data rather than live fares.
- Prediction quality depends on dataset coverage and model accuracy.
- Some flight characteristics are fixed in the current API.
- The departure date is informational and is not directly used
  as a model feature.
- Frontend and backend integration testing is pending.
- Experimental optimization results require further verification.

## Future Enhancements

- Integration with real-time flight pricing APIs.
- Improved prediction accuracy using advanced machine learning models.
- Interactive price trend visualizations.
- Expanded airline and route coverage.
- Automated testing and cloud deployment.
- Prediction uncertainty estimation.

## Author and Contributions

### Priyanka More

M.S. Computer Science
University of Louisville, Kentucky, USA

Individual contributions to the original academic project:

- React and TypeScript frontend development.
- Greedy Search algorithm implementation.
- Simulated Annealing algorithm implementation.
- Experimental analysis and technical documentation.

### Acknowledgments

The original academic project was completed in collaboration
with Divvela Sudheer Kumar, who contributed to data preprocessing,
machine learning model development, and backend implementation.

## Project Status

Academic project prepared for portfolio presentation.
Application testing, result reproduction, and dataset license
verification are pending.
