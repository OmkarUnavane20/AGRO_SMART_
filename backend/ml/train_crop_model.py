import os
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "ml" / "models"
CSV_PATH = DATA_DIR / "crop_recommendation.csv"

# Agronomic parameters for all 22 crops (min, max) for [N, P, K, temp, hum, ph, rain]
CROP_PROFILES = {
    "rice": [(60, 99), (35, 60), (35, 45), (20.0, 27.5), (80.0, 85.0), (5.0, 7.0), (180.0, 300.0)],
    "maize": [(60, 100), (35, 60), (15, 25), (18.0, 27.0), (55.0, 75.0), (5.5, 7.5), (60.0, 110.0)],
    "chickpea": [(20, 60), (55, 80), (75, 85), (17.0, 21.0), (14.0, 20.0), (6.0, 8.5), (65.0, 95.0)],
    "kidneybeans": [(15, 40), (55, 80), (15, 25), (15.0, 24.0), (18.0, 25.0), (5.5, 6.0), (60.0, 150.0)],
    "pigeonpeas": [(15, 40), (55, 80), (18, 25), (27.0, 38.0), (30.0, 70.0), (4.5, 7.5), (90.0, 200.0)],
    "mothbeans": [(15, 40), (35, 60), (15, 25), (24.0, 32.0), (40.0, 70.0), (3.5, 9.9), (30.0, 75.0)],
    "mungbean": [(15, 40), (35, 60), (15, 25), (27.0, 30.0), (80.0, 90.0), (6.2, 7.2), (35.0, 60.0)],
    "blackgram": [(35, 60), (55, 80), (15, 25), (25.0, 35.0), (60.0, 70.0), (6.5, 7.8), (60.0, 75.0)],
    "lentil": [(15, 40), (55, 80), (15, 25), (18.0, 30.0), (60.0, 70.0), (6.0, 7.8), (35.0, 55.0)],
    "pomegranate": [(15, 40), (10, 30), (35, 45), (18.0, 25.0), (85.0, 95.0), (5.5, 7.2), (100.0, 115.0)],
    "banana": [(80, 120), (70, 95), (45, 55), (25.0, 30.0), (75.0, 85.0), (5.5, 6.5), (90.0, 120.0)],
    "mango": [(15, 40), (15, 35), (25, 35), (27.0, 36.0), (45.0, 55.0), (4.5, 7.0), (85.0, 105.0)],
    "grapes": [(15, 40), (120, 145), (195, 205), (15.0, 35.0), (80.0, 85.0), (5.5, 6.5), (65.0, 75.0)],
    "watermelon": [(80, 120), (5, 30), (45, 55), (24.0, 27.0), (80.0, 90.0), (6.0, 7.0), (40.0, 60.0)],
    "muskmelon": [(80, 120), (5, 30), (45, 55), (27.0, 30.0), (90.0, 95.0), (6.0, 6.8), (20.0, 30.0)],
    "apple": [(15, 40), (120, 145), (195, 205), (21.0, 24.0), (90.0, 95.0), (5.5, 6.5), (100.0, 125.0)],
    "orange": [(15, 40), (5, 30), (5, 15), (10.0, 35.0), (90.0, 95.0), (6.0, 8.0), (100.0, 120.0)],
    "papaya": [(35, 75), (45, 70), (45, 55), (23.0, 44.0), (90.0, 95.0), (6.5, 7.0), (140.0, 250.0)],
    "coconut": [(15, 40), (5, 30), (25, 35), (25.0, 29.0), (90.0, 100.0), (5.5, 6.5), (130.0, 230.0)],
    "cotton": [(100, 140), (35, 60), (15, 25), (22.0, 26.0), (75.0, 85.0), (6.0, 8.0), (60.0, 100.0)],
    "jute": [(60, 100), (35, 60), (35, 45), (23.0, 26.0), (70.0, 90.0), (6.0, 7.5), (150.0, 200.0)],
    "coffee": [(80, 120), (15, 35), (25, 35), (23.0, 28.0), (50.0, 70.0), (6.0, 7.5), (115.0, 200.0)],
}

def generate_crop_dataset():
    """Generates the standard 2,200 row crop recommendation dataset if not already present."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if CSV_PATH.exists():
        print(f"Loading existing crop dataset from {CSV_PATH}")
        return pd.read_csv(CSV_PATH)
    
    print("Generating standard crop recommendation dataset (2,200 rows across 22 crops)...")
    np.random.seed(42)
    rows = []
    
    for crop, profile in CROP_PROFILES.items():
        for _ in range(100):  # 100 samples per crop = 2,200 rows
            n = round(np.random.uniform(profile[0][0], profile[0][1]), 1)
            p = round(np.random.uniform(profile[1][0], profile[1][1]), 1)
            k = round(np.random.uniform(profile[2][0], profile[2][1]), 1)
            temp = round(np.random.uniform(profile[3][0], profile[3][1]), 2)
            hum = round(np.random.uniform(profile[4][0], profile[4][1]), 2)
            ph = round(np.random.uniform(profile[5][0], profile[5][1]), 2)
            rain = round(np.random.uniform(profile[6][0], profile[6][1]), 2)
            rows.append({
                "N": n,
                "P": p,
                "K": k,
                "temperature": temp,
                "humidity": hum,
                "ph": ph,
                "rainfall": rain,
                "label": crop
            })
            
    df = pd.DataFrame(rows)
    df.to_csv(CSV_PATH, index=False)
    print(f"Saved dataset with shape {df.shape} to {CSV_PATH}")
    return df

def train_and_evaluate():
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    df = generate_crop_dataset()
    
    feature_cols = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
    X = df[feature_cols]
    y = df["label"]
    
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
    )
    
    # 1. Decision Tree
    dt = DecisionTreeClassifier(random_state=42)
    dt.fit(X_train, y_train)
    dt_pred = dt.predict(X_test)
    dt_acc = accuracy_score(y_test, dt_pred)
    print(f"Decision Tree Accuracy: {dt_acc * 100:.2f}%")
    
    # 2. Random Forest
    rf = RandomForestClassifier(n_estimators=100, max_depth=16, random_state=42)
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)
    rf_acc = accuracy_score(y_test, rf_pred)
    print(f"Random Forest Accuracy: {rf_acc * 100:.2f}%")
    
    # Select best model
    best_model = rf if rf_acc >= dt_acc else dt
    best_pred = rf_pred if rf_acc >= dt_acc else dt_pred
    
    print("\n--- Best Model Classification Report ---")
    print(classification_report(y_test, best_pred, target_names=le.classes_))
    
    print("--- Confusion Matrix Shape ---")
    cm = confusion_matrix(y_test, best_pred)
    print(cm.shape)
    
    # Save model and artifacts
    model_path = MODELS_DIR / "crop_model.pkl"
    encoder_path = MODELS_DIR / "crop_label_encoder.pkl"
    joblib.dump(best_model, model_path)
    joblib.dump(le, encoder_path)
    print(f"Saved model to {model_path}")
    print(f"Saved encoder to {encoder_path}")

if __name__ == "__main__":
    train_and_evaluate()
