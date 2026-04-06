import joblib
import os
import numpy as np
import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="sklearn")

models_dir = r"c:\Users\Rebika\OneDrive\Desktop\krishi-mitra\models"
crop_model = joblib.load(os.path.join(models_dir, 'crop_model.pkl'))
crop_scaler = joblib.load(os.path.join(models_dir, 'crop_scaler.pkl'))

def test(n, p, k, t, h, ph, r):
    feats = np.array([[n, p, k, t, h, ph, r]])
    res = crop_model.predict(feats)[0]
    return res

results = [
    test(90, 42, 43, 20, 82, 6.5, 202),
    test(100, 60, 40, 25, 70, 6.0, 100),
    test(40, 60, 80, 20, 15, 7.0, 80),
    test(100, 20, 30, 25, 50, 5.5, 150),
    test(80, 40, 40, 30, 80, 6.5, 180),
    test(10, 120, 200, 22, 90, 6.0, 110),
    test(20, 10, 10, 25, 90, 7.5, 100)
]

for i, r in enumerate(results):
    print(f"Test {i+1}: Result={r}")

if len(set(results)) > 1:
    print("SENSITIVITY: Model is SENSITIVE to inputs.")
else:
    print("SENSITIVITY: Model is NOT SENSITIVE to inputs.")
