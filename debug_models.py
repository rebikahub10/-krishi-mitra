import joblib
import os
import sys
import numpy as np

# Use the venv python to run this
models_dir = r"c:\Users\Rebika\OneDrive\Desktop\krishi-mitra\models"

print("--- DETAILED CROP MODEL INSPECTION ---")
try:
    crop_model = joblib.load(os.path.join(models_dir, 'crop_model.pkl'))
    print(f"Model type: {type(crop_model)}")
    print(f"Model Classes: {crop_model.classes_}")
    print(f"Model Classes Type: {type(crop_model.classes_[0])}")
except Exception as e:
    print(f"Error loading crop model: {e}")

try:
    crop_le = joblib.load(os.path.join(models_dir, 'crop_label_encoder.pkl'))
    print(f"LE type: {type(crop_le)}")
    print(f"LE Classes: {crop_le.classes_}")
    
    # Test a prediction
    test_val = crop_model.classes_[0]
    print(f"Testing inverse_transform on {test_val}...")
    decoded = crop_le.inverse_transform([test_val])
    print(f"Decoded: {decoded}")
except Exception as e:
    print(f"Error during LE test: {e}")
