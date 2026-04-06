import joblib
import os
import sys

# Add the project directory to path
sys.path.append(r"c:\Users\Rebika\OneDrive\Desktop\krishi-mitra")

models_dir = r"c:\Users\Rebika\OneDrive\Desktop\krishi-mitra\models"

print("--- CROP MODEL INSPECTION ---")
try:
    crop_model = joblib.load(os.path.join(models_dir, 'crop_model.pkl'))
    print(f"Model Classes: {list(crop_model.classes_)}")
except Exception as e:
    print(f"Error loading crop model: {e}")

try:
    crop_le = joblib.load(os.path.join(models_dir, 'crop_label_encoder.pkl'))
    print(f"LE Classes: {list(crop_le.classes_)}")
except Exception as e:
    print(f"Error loading label encoder: {e}")
