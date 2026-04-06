import joblib
import os
import numpy as np
import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="sklearn")

models_dir = r"c:\Users\Rebika\OneDrive\Desktop\krishi-mitra\models"
crop_model = joblib.load(os.path.join(models_dir, 'crop_model.pkl'))
crop_scaler = joblib.load(os.path.join(models_dir, 'crop_scaler.pkl'))

print("--- TESTING RAW MODEL SENSITIVITY ---")

# Test 1: Rice-like conditions (High Rainfall)
# Features: N, P, K, Temp, Hum, pH, Rain
features1 = np.array([[90, 42, 43, 20, 82, 6.5, 202]])
pred1 = crop_model.predict(features1)[0]
probas1 = crop_model.predict_proba(features1)[0]
top_idx1 = np.argmax(probas1)
print(f"Test 1 (High Rain 202): Pred={pred1}, Confidence={probas1[top_idx1]:.2f}")

# Test 2: Low Rainfall conditions
features2 = np.array([[90, 42, 43, 20, 82, 6.5, 50]])
pred2 = crop_model.predict(features2)[0]
probas2 = crop_model.predict_proba(features2)[0]
top_idx2 = np.argmax(probas2)
print(f"Test 2 (Low Rain 50): Pred={pred2}, Confidence={probas2[top_idx2]:.2f}")

if pred1 == pred2:
    print("WARNING: Model returned SAME prediction for different rainfall!")
else:
    print("SUCCESS: Model returned DIFFERENT predictions!")
