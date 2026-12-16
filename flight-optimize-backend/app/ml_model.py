import joblib

model = joblib.load("price_model.pkl")

def predict_price(input_dict):
    import pandas as pd
    df = pd.DataFrame([input_dict])
    return float(model.predict(df)[0])
