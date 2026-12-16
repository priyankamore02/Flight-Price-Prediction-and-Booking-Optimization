import pandas as pd


def load_flight_data(path="data/flight_price.csv"):
    df = pd.read_csv(path)

    # Remove unnecessary column
    df = df.drop(columns=["flight"], errors="ignore")

    # Convert stops to numeric
    stop_map = {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3
    }
    df["stops"] = df["stops"].map(stop_map).fillna(0)

    # Convert types
    df["duration"] = df["duration"].astype(float)
    df["days_left"] = df["days_left"].astype(int)

    df.dropna(inplace=True)
    return df
