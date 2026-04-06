import joblib
import os
import numpy as np
import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="sklearn")

models_dir = r"c:\Users\Rebika\OneDrive\Desktop\krishi-mitra\models"
crop_model = joblib.load(os.path.join(models_dir, 'crop_model.pkl'))

# Model specific means and variances
m = np.array([50.547, 53.339, 48.143, 25.609, 71.416, 6.473, 103.451])
v = np.array([1358.095, 1084.928, 2569.921, 25.795, 496.153, 0.613, 3022.469])
s = np.sqrt(v)

def manual_test(n, p, k, t, hum, ph, r):
    feats = np.array([n, p, k, t, hum, ph, r])
    sc = (feats - m) / s
    res_idx = crop_model.predict(sc.reshape(1, -1))[0]
    return res_idx

print(f"Rice-like: {manual_test(90, 42, 43, 20, 82, 6.5, 202)}")
print(f"Chickpea-like: {manual_test(40, 60, 80, 20, 15, 7.0, 80)}")
print(f"Apple-like: {manual_test(10, 120, 200, 22, 90, 6.0, 110)}")
