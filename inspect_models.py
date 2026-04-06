import joblib
import os
import sys

# Add the project directory to path
sys.path.append(r"c:\Users\Rebika\OneDrive\Desktop\krishi-mitra")

models_dir = r"c:\Users\Rebika\OneDrive\Desktop\krishi-mitra\models"
model_files = ["crop_model.pkl", "yield_model.pkl", "fertilizer_model.pkl"]

output_file = "model_info.txt"

with open(output_file, "w") as f:
    for model_file in model_files:
        path = os.path.join(models_dir, model_file)
        if os.path.exists(path):
            try:
                model = joblib.load(path)
                f.write(f"Model: {model_file}\n")
                f.write(f"Class: {model.__class__.__name__}\n")
                if hasattr(model, "steps"):
                    f.write(f"Pipeline: {[s[0] for s in model.steps]}\n")
                    f.write(f"Final Estimator: {model.steps[-1][1].__class__.__name__}\n")
                f.write("-" * 20 + "\n")
            except Exception as e:
                f.write(f"Error loading {model_file}: {str(e)}\n")
        else:
            f.write(f"{model_file} not found.\n")
