import os
import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


DATA_PATH = "datasets/crop_yield_sample.csv"
MODEL_PATH = "models/crop_yield_model.pkl"


def train_model():
    data = pd.read_csv(DATA_PATH)

    X = data.drop("yield_ton_per_hectare", axis=1)
    y = data["yield_ton_per_hectare"]

    categorical_features = ["crop_type"]
    numeric_features = [
        "rainfall_mm",
        "temperature_c",
        "humidity",
        "soil_moisture",
        "ndvi",
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            ("crop", OneHotEncoder(handle_unknown="ignore"), categorical_features),
            ("num", StandardScaler(), numeric_features),
        ]
    )

    model = RandomForestRegressor(
        n_estimators=300,
        max_depth=8,
        random_state=42,
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model),
        ]
    )

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
    )

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    print("MAE:", round(mean_absolute_error(y_test, predictions), 2))
    print("R2:", round(r2_score(y_test, predictions), 2))

    os.makedirs("models", exist_ok=True)
    joblib.dump(pipeline, MODEL_PATH)

    print(f"Model saved at: {MODEL_PATH}")


if __name__ == "__main__":
    train_model()