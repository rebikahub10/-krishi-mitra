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

print(f"1: {test(90, 42, 43, 20, 82, 6.5, 202)}")
print(f"2: {test(100, 60, 40, 25, 70, 6.0, 100)}")
print(f"3: {test(40, 60, 80, 20, 15, 7.0, 80)}")
print(f"4: {test(100, 20, 30, 25, 50, 5.5, 150)}")
print(f"5: {test(80, 40, 40, 30, 80, 6.5, 180)}")
print(f"6: {test(10, 120, 200, 22, 90, 6.0, 110)}")
print(f"7: {test(20, 10, 10, 25, 90, 7.5, 100)}")
print("---DONE---")
