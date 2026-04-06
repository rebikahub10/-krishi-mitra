import sys
import joblib
import os

print(f"Python Version: {sys.version}")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "models", "crop_model.pkl")

try:
    model = joblib.load(model_path)
    print("Successfully loaded crop_model.pkl")
except Exception as e:
    print(f"Error: {e}")
