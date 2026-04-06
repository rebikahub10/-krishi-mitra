import joblib
import os
import numpy as np
import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="sklearn")

models_dir = r"c:\Users\Rebika\OneDrive\Desktop\krishi-mitra\models"
crop_model = joblib.load(os.path.join(models_dir, 'crop_model.pkl'))
crop_scaler = joblib.load(os.path.join(models_dir, 'crop_scaler.pkl'))

def get_name(idx):
    le = joblib.load(os.path.join(models_dir, 'crop_label_encoder.pkl'))
    return le.inverse_transform([idx])[0]

def test(n, p, k, t, h, ph, r):
    feats = np.array([[n, p, k, t, h, ph, r]])
    res_idx = crop_model.predict(feats)[0]
    return f"{res_idx} ({get_name(res_idx)})"

print(f"Rice-like: {test(90, 42, 43, 20, 82, 6.5, 202)}")
print(f"Maize-like: {test(100, 60, 40, 25, 70, 6.0, 100)}")
print(f"Chickpea-like: {test(40, 60, 80, 20, 15, 7.0, 80)}")
print(f"Apple-like: {test(10, 120, 200, 22, 90, 6.0, 110)}")
print(f"Orange-like: {test(20, 10, 10, 25, 90, 7.5, 100)}")
