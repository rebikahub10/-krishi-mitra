import json
import os

langs = ["en", "hi", "od"]

updates = {
    "en": {
        "nav_fertilizer": "Fertilizer",
        "label_moisture": "Moisture (%)",
        "placeholder_moisture": "e.g. 35",
        "label_soil_type": "Soil Type",
        "select_soil_type": "Select Soil Type",
        "fertilizer_pred_heading": "Fertilizer Prediction",
        "label_predict_fertilizer": "Predict Fertilizer",
        "recommended_fertilizer": "Recommended Fertilizer"
    },
    "hi": {
        "nav_fertilizer": "उर्वरक (Fertilizer)",
        "label_moisture": "नमी (Moisture %)",
        "placeholder_moisture": "e.g. 35",
        "label_soil_type": "मिट्टी का प्रकार",
        "select_soil_type": "मिट्टी चुनें",
        "fertilizer_pred_heading": "उर्वरक भविष्यवाणी",
        "label_predict_fertilizer": "उर्वरक की भविष्यवाणी करें",
        "recommended_fertilizer": "अनुशंसित उर्वरक"
    },
    "od": {
        "nav_fertilizer": "ସାର (Fertilizer)",
        "label_moisture": "ଆର୍ଦ୍ରତା (Moisture %)",
        "placeholder_moisture": "e.g. 35",
        "label_soil_type": "ମାଟିର ପ୍ରକାର",
        "select_soil_type": "ମାଟି ବାଛନ୍ତୁ",
        "fertilizer_pred_heading": "ସାର ପୂର୍ବାନୁମାନ",
        "label_predict_fertilizer": "ସାର ପୂର୍ବାନୁମାନ କରନ୍ତୁ",
        "recommended_fertilizer": "ଅନୁମୋଦିତ ସାର"
    }
}

for lang in langs:
    filepath = os.path.join("lang", f"{lang}.json")
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        for k, v in updates[lang].items():
            if k not in data:
                data[k] = v
                
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
