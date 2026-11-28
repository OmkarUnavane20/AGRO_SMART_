"""
Crop Price Trend Prediction Model Training.
Uses historical Agmarknet Mandi prices to forecast 7-day and 30-day commodity price trends.
Features:
  - commodity (encoded)
  - state (encoded)
  - market (encoded)
  - month (1-12)
  - day_of_year (1-365)
  - lag_7 (price 7 days ago)
  - lag_30 (price 30 days ago)
  - rolling_mean_14 (14-day moving average)
"""
import os
from pathlib import Path
from datetime import datetime, timedelta
import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error
from sklearn.preprocessing import LabelEncoder

import sys
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "ml" / "models"
CSV_PATH = DATA_DIR / "mandi_prices.csv"
MODEL_PATH = MODELS_DIR / "price_model.pkl"
METADATA_PATH = MODELS_DIR / "price_metadata.pkl"

def prepare_feature_dataset(df):
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(by=["commodity", "market", "date"]).reset_index(drop=True)
    
    # Feature engineering per commodity & market group
    processed_dfs = []
    for (comm, mkt), group in df.groupby(["commodity", "market"]):
        group = group.sort_values(by="date").copy()
        group["month"] = group["date"].dt.month
        try:
            group["day_of_year"] = group["date"].dt.day_of_year
        except AttributeError:
            group["day_of_year"] = group["date"].dt.dayofyear
        
        # Lag features
        group["lag_7"] = group["modal_price"].shift(7).bfill()
        group["lag_30"] = group["modal_price"].shift(30).bfill()
        group["rolling_mean_14"] = group["modal_price"].rolling(window=14, min_periods=1).mean()
        
        # Target: price in 7 days
        group["target_price"] = group["modal_price"].shift(-7)
        processed_dfs.append(group)
        
    final_df = pd.concat(processed_dfs, ignore_index=True)
    final_df = final_df.dropna(subset=["target_price"]).reset_index(drop=True)
    return final_df

def train_price_model():
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    
    if not CSV_PATH.exists():
        from services.agmarknet_service import generate_synthetic_mandi_prices
        df = generate_synthetic_mandi_prices()
    else:
        df = pd.read_csv(CSV_PATH)
        
    featured_df = prepare_feature_dataset(df)
    
    # Encoders
    le_comm = LabelEncoder()
    le_state = LabelEncoder()
    le_market = LabelEncoder()
    
    featured_df["comm_enc"] = le_comm.fit_transform(featured_df["commodity"])
    featured_df["state_enc"] = le_state.fit_transform(featured_df["state"])
    featured_df["market_enc"] = le_market.fit_transform(featured_df["market"])
    
    feature_cols = [
        "comm_enc", "state_enc", "market_enc",
        "month", "day_of_year", "lag_7", "lag_30", "rolling_mean_14"
    ]
    
    # Time-based train-test split (last 20% by date for test)
    split_idx = int(len(featured_df) * 0.8)
    train_df = featured_df.iloc[:split_idx]
    test_df = featured_df.iloc[split_idx:]
    
    X_train, y_train = train_df[feature_cols], train_df["target_price"]
    X_test, y_test = test_df[feature_cols], test_df["target_price"]
    
    # Train Gradient Boosting Regressor
    model = GradientBoostingRegressor(n_estimators=100, learning_rate=0.08, max_depth=5, random_state=42)
    model.fit(X_train, y_train)
    
    preds = model.predict(X_test)
    mae = mean_absolute_error(y_test, preds)
    rmse = root_mean_squared_error(y_test, preds)
    
    print("\n--- Price Prediction Model Metrics ---")
    print(f"Mean Absolute Error (MAE): Rs. {mae:.2f}/quintal")
    print(f"Root Mean Squared Error (RMSE): Rs. {rmse:.2f}/quintal")
    
    # Save model and metadata
    joblib.dump(model, MODEL_PATH)
    metadata = {
        "le_comm": le_comm,
        "le_state": le_state,
        "le_market": le_market,
        "feature_cols": feature_cols,
        "commodities": list(le_comm.classes_),
        "states": list(le_state.classes_),
        "markets": list(le_market.classes_),
        "last_trained": datetime.now().isoformat()
    }
    joblib.dump(metadata, METADATA_PATH)
    print(f"Model saved to {MODEL_PATH}")
    print(f"Metadata saved to {METADATA_PATH}")

if __name__ == "__main__":
    train_price_model()
