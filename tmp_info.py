import joblib
import os

base = "models"
with open("tmp_info.txt", "w") as f:
    try:
        cols = joblib.load(os.path.join(base, "fertilizer_feature_cols.pkl"))
        f.write(f"Columns: {cols}\n")
    except Exception as e:
        f.write(f"Cols error: {e}\n")

    try:
        c_s = joblib.load(os.path.join(base, "fertilizer_le_soil.pkl"))
        f.write(f"Soil types: {c_s.classes_}\n")
    except Exception as e:
        pass

    try:
        c_c = joblib.load(os.path.join(base, "fertilizer_le_crop.pkl"))
        f.write(f"Crop types: {c_c.classes_}\n")
    except Exception as e:
        pass

    try:
        c_f = joblib.load(os.path.join(base, "fertilizer_le_fert.pkl"))
        f.write(f"Fert types: {c_f.classes_}\n")
    except Exception as e:
        pass
