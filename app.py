from flask import Flask, render_template, request, session, redirect, url_for, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
import config
import json
import os
import requests
import joblib
import numpy as np

# ══════════════════════════════════════════════════════════════
# 1. MODEL LOADING (Global)
# ══════════════════════════════════════════════════════════════
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# --- Crop Model Files ---
crop_model = None
crop_scaler = None
crop_label_encoder = None

def load_crop_files():
    global crop_model, crop_scaler, crop_label_encoder
    try:
        model_path = os.path.join(BASE_DIR, 'models', 'crop_model.pkl')
        if os.path.exists(model_path):
            crop_model = joblib.load(model_path)
    except Exception as e:
        print(f"Error loading crop_model.pkl: {e}")

    try:
        scaler_path = os.path.join(BASE_DIR, 'models', 'crop_scaler.pkl')
        if os.path.exists(scaler_path):
            crop_scaler = joblib.load(scaler_path)
    except Exception as e:
        print(f"Error loading crop_scaler.pkl: {e}")

    try:
        le_path = os.path.join(BASE_DIR, 'models', 'crop_label_encoder.pkl')
        if os.path.exists(le_path):
            crop_label_encoder = joblib.load(le_path)
    except Exception as e:
        print(f"Error loading crop_label_encoder.pkl: {e}")

load_crop_files()

# --- Fertilizer Model Files ---
fertilizer_model = None
fertilizer_le_soil = None
fertilizer_le_crop = None
fertilizer_le_fert = None
fertilizer_feature_cols = None
try:
    fertilizer_model = joblib.load(os.path.join(BASE_DIR, 'models', 'fertilizer_model.pkl'))
    fertilizer_le_soil = joblib.load(os.path.join(BASE_DIR, 'models', 'fertilizer_le_soil.pkl'))
    fertilizer_le_crop = joblib.load(os.path.join(BASE_DIR, 'models', 'fertilizer_le_crop.pkl'))
    fertilizer_le_fert = joblib.load(os.path.join(BASE_DIR, 'models', 'fertilizer_le_fert.pkl'))
    fertilizer_feature_cols = joblib.load(os.path.join(BASE_DIR, 'models', 'fertilizer_feature_cols.pkl'))
except Exception as e:
    print(f"Warning: Could not load Fertilizer Recommendation files: {e}")

# --- Yield Model Files ---
yield_model = None
yield_le_state = None
yield_le_season = None
yield_le_crop = None
try:
    yield_model = joblib.load(os.path.join(BASE_DIR, 'models', 'yield_model.pkl'))
    yield_le_state = joblib.load(os.path.join(BASE_DIR, 'models', 'yield_le_state.pkl'))
    yield_le_season = joblib.load(os.path.join(BASE_DIR, 'models', 'yield_le_season.pkl'))
    yield_le_crop = joblib.load(os.path.join(BASE_DIR, 'models', 'yield_le_crop.pkl'))
except Exception as e:
    print(f"Warning: Could not load Yield Prediction files: {e}")

# Ideal NPK values for common crops
IDEAL_NPK = {
    "rice": {"N": 90, "P": 45, "K": 45},
    "maize": {"N": 120, "P": 60, "K": 40},
    "wheat": {"N": 120, "P": 60, "K": 40},
    "cotton": {"N": 120, "P": 60, "K": 60},
    "sugarcane": {"N": 200, "P": 100, "K": 100},
    "jute": {"N": 80, "P": 40, "K": 40},
    "coffee": {"N": 150, "P": 90, "K": 120},
    "soybean": {"N": 20, "P": 80, "K": 40},
    "default": {"N": 100, "P": 50, "K": 50}
}

# Global region data
REGION_CROPS = {}
try:
    region_path = os.path.join(os.path.dirname(__file__), "static", "region_crops.json")
    if os.path.exists(region_path):
        with open(region_path, "r", encoding="utf-8") as f:
            REGION_CROPS = json.load(f)
except Exception as e:
    print(f"Warning: Could not load region_crops.json: {e}")

def get_fertilizer_advice(crop_name, n, p, k):
    ideal = IDEAL_NPK.get(str(crop_name).lower(), IDEAL_NPK["default"])
    advice = []
    
    if n < ideal["N"] - 15:
        advice.append("Your Nitrogen is low. Apply Urea @ recommended rate.")
    elif n > ideal["N"] + 15:
        advice.append("Your Nitrogen is high. Reduce Urea application.")
        
    if p < ideal["P"] - 10:
        advice.append("Your Phosphorus is low. Apply DAP.")
    elif p > ideal["P"] + 10:
        advice.append("Your Phosphorus is high. Reduce DAP application.")
        
    if k < ideal["K"] - 10:
        advice.append("Your Potassium is low. Apply MOP.")
    elif k > ideal["K"] + 10:
        advice.append("Your Potassium is high. Reduce MOP application.")
        
    if not advice:
        return "Your soil nutrients are well balanced for this crop."
    return " ".join(advice)

app = Flask(__name__)
app.secret_key = config.SECRET_KEY
app.config["SQLALCHEMY_DATABASE_URI"] = config.SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = config.SQLALCHEMY_TRACK_MODIFICATIONS

db = SQLAlchemy(app)

LANG_DIR = os.path.join(os.path.dirname(__file__), "lang")


def load_lang(lang_code):
    """Load language JSON file and return the dictionary."""
    filepath = os.path.join(LANG_DIR, f"{lang_code}.json")
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    # Fallback to English
    with open(os.path.join(LANG_DIR, "en.json"), "r", encoding="utf-8") as f:
        return json.load(f)


def get_lang():
    return session.get("lang", "en")

@app.route("/")
def index():
    lang_code = get_lang()
    lang = load_lang(lang_code)
    return render_template("index.html", lang=lang, lang_code=lang_code)


@app.route("/predict", methods=["POST"])
def predict():
    try:
        # 1. Parse Input
        n = float(request.form.get("nitrogen", 0))
        p = float(request.form.get("phosphorus", 0))
        k = float(request.form.get("potassium", 0))
        temp = float(request.form.get("temperature", 0))
        hum = float(request.form.get("humidity", 0))
        ph = float(request.form.get("ph", 0))
        rain = float(request.form.get("rainfall", 0))
        state = request.form.get("state", "").strip()
        
        print(f"DEBUG: Processing prediction for N={n}, P={p}, K={k}, T={temp}, H={hum}, pH={ph}, R={rain}, State={state}")

        if crop_model is None:
            lang_code = get_lang()
            lang = load_lang(lang_code)
            return render_template("error.html", message="Crop recommendation model is missing. Please check models/crop_model.pkl", lang=lang, lang_code=lang_code), 500

        # 2. Predict Top Crop
        features = np.array([[n, p, k, temp, hum, ph, rain]])

        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            # Ensure we have a model
            if crop_model is None:
                raise ValueError("Crop model is not loaded.")

            top_crops = []
            if hasattr(crop_model, "predict_proba"):
                probas = crop_model.predict_proba(features)[0]
                classes = crop_model.classes_
                top3_idx = np.argsort(probas)[::-1][:3]
                
                for idx in top3_idx:
                    class_val = classes[idx]
                    name = str(class_val).title()
                    if crop_label_encoder is not None:
                        try:
                            name = str(crop_label_encoder.inverse_transform([class_val])[0]).title()
                        except Exception as e:
                            print(f"Decoding error for {class_val}: {e}")
                    
                    conf = float("{:.2f}".format(float(probas[idx]) * 100))
                    top_crops.append({"name": name, "confidence": conf})
            else:
                prediction = crop_model.predict(features)[0]
                name = str(prediction).title()
                if crop_label_encoder is not None:
                    try:
                        name = str(crop_label_encoder.inverse_transform([prediction])[0]).title()
                    except Exception as e:
                        print(f"Decoding error for {prediction}: {e}")
                top_crops = [{"name": name, "confidence": 100.0}]

        assert len(top_crops) > 0, "Top crops list must not be empty"
        top_crop_name = str(top_crops[0]["name"])
        
        # 3. Rule-based Fertilizer Advice
        fertilizer_advice = get_fertilizer_advice(top_crop_name, n, p, k)
        
        # 4. Regional Check
        is_regional = False
        if state and state in REGION_CROPS:
            state_crops = [str(c).lower() for c in REGION_CROPS.get(state, [])]
            if str(top_crop_name).lower() in state_crops:
                is_regional = True

        # 5. Render Result
        lang_code = get_lang()
        lang = load_lang(lang_code)
        return render_template(
            "result.html",
            top_crops=top_crops,
            fertilizer_advice=fertilizer_advice,
            is_regional=is_regional,
            selected_state=state,
            lang=lang,
            lang_code=lang_code
        )

    except Exception as e:
        lang_code = get_lang()
        lang = load_lang(lang_code)
        print(f"CRITICAL: Prediction error: {e}")
        return render_template("error.html", message=f"Prediction Error: {str(e)}", lang=lang, lang_code=lang_code), 400

@app.route("/yield")
def yield_page():
    lang_code = get_lang()
    lang = load_lang(lang_code)
    return render_template("yield.html", lang=lang, lang_code=lang_code)


@app.route("/yield-predict", methods=["POST"])
def yield_predict():
    try:
        lang_code = get_lang()
        lang = load_lang(lang_code)

        state = request.form.get("state", "").strip()
        season = request.form.get("season", "").strip()
        crop = request.form.get("crop", "").strip()
        area = float(request.form.get("area", 0))

        if yield_model is None or yield_le_state is None or yield_le_season is None or yield_le_crop is None:
            return render_template("error.html", message="Yield prediction model or encoders are missing in the models/ folder.", lang=lang, lang_code=lang_code), 500

        try:
            # Explicitly ensure models are not None for the linter and safety
            curr_state_le = yield_le_state
            curr_season_le = yield_le_season
            curr_crop_le = yield_le_crop
            curr_model = yield_model

            if curr_state_le is None or curr_season_le is None or curr_crop_le is None or curr_model is None:
                raise ValueError("Model components unexpectedly None during prediction.")

            encoded_state = curr_state_le.transform([state])[0]
            encoded_season = curr_season_le.transform([season])[0]
            encoded_crop = curr_crop_le.transform([crop])[0]
        except Exception as e:
            print(f"Yield encoding error: {e}")
            # Encoder error => unseen data
            return render_template("yield.html", error="Yield data not available for this specific combination.", lang=lang, lang_code=lang_code)

        features = np.array([[encoded_state, encoded_season, encoded_crop]])
        
        # Safe access to model
        raw_pred = curr_model.predict(features)[0]
        predicted_yield = float("{:.2f}".format(float(raw_pred)))
        total_production = float("{:.2f}".format(predicted_yield * area * 0.4047))

        return render_template(
            "yield.html",
            lang=lang,
            lang_code=lang_code,
            prediction=predicted_yield,
            production=total_production,
            state=state,
            season=season,
            crop=crop,
            area=area
        )

    except Exception as e:
        return render_template("error.html", message=f"Yield Prediction Error: {str(e)}", lang=lang, lang_code=lang_code), 400



@app.route("/fertilizer")
def fertilizer_page():
    lang_code = get_lang()
    lang = load_lang(lang_code)
    return render_template("fertilizer.html", lang=lang, lang_code=lang_code)

@app.route("/fertilizer-predict", methods=["POST"])
def fertilizer_predict():
    try:
        lang_code = get_lang()
        lang = load_lang(lang_code)

        temp = float(request.form.get("temperature", 0))
        moisture = float(request.form.get("moisture", 0))
        soil_type = request.form.get("soil_type", "").strip()
        crop_type = request.form.get("crop_type", "").strip()
        n = float(request.form.get("nitrogen", 0))
        p = float(request.form.get("phosphorus", 0))
        k = float(request.form.get("potassium", 0))

        if fertilizer_model is None or fertilizer_le_soil is None or fertilizer_le_crop is None or fertilizer_le_fert is None:
            return render_template("fertilizer.html", error="Fertilizer prediction model or encoders are missing in the models/ folder.", lang=lang, lang_code=lang_code)

        try:
            encoded_soil = fertilizer_le_soil.transform([soil_type])[0]
            encoded_crop = fertilizer_le_crop.transform([crop_type])[0]
        except Exception as e:
            print(f"Fertilizer encoding error: {e}")
            return render_template("fertilizer.html", error="Fertilizer data not available for this soil or crop type.", lang=lang, lang_code=lang_code)

        # Expected features: ['Temparature', 'Moisture', 'Soil Type Enc', 'Crop Type Enc', 'Nitrogen', 'Potassium', 'Phosphorous']
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            features = np.array([[temp, moisture, encoded_soil, encoded_crop, n, k, p]])
            raw_pred = fertilizer_model.predict(features)[0]
            predicted_fert = fertilizer_le_fert.inverse_transform([raw_pred])[0]

        return render_template(
            "fertilizer.html",
            lang=lang,
            lang_code=lang_code,
            prediction=predicted_fert
        )

    except Exception as e:
        lang_code = get_lang()
        lang = load_lang(lang_code)
        import traceback
        traceback.print_exc()
        return render_template("fertilizer.html", error=f"Prediction Error: {str(e)}", lang=lang, lang_code=lang_code)

@app.route("/dashboard")
def dashboard():
    lang_code = get_lang()
    lang = load_lang(lang_code)
    
    data_path = os.path.join(app.root_path, "static", "dashboard_data.json")
    dashboard_data = {}
    if os.path.exists(data_path):
        with open(data_path, "r", encoding="utf-8") as f:
            dashboard_data = json.load(f)
            
    return render_template("dashboard.html", lang=lang, lang_code=lang_code, dashboard_data=dashboard_data)


@app.route("/get-weather")
def get_weather():
    district = request.args.get("district", "")
    if not district:
        return jsonify({"error": "Could not fetch weather data. Please enter manually."}), 400

    try:
        api_key = config.WEATHER_API_KEY
    except AttributeError:
        return jsonify({"error": "Could not fetch weather data. Please enter manually."}), 400

    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={district},IN&appid={api_key}&units=metric"
        resp = requests.get(url, timeout=10)
        data = resp.json()

        if resp.status_code == 200:
            rain = data.get("rain") or {}
            rainfall = rain.get("1h", rain.get("3h", 0))
            return jsonify({
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "rainfall": rainfall
            })
        else:
            return jsonify({"error": "Could not fetch weather data. Please enter manually."}), 400
    except Exception:
        return jsonify({"error": "Could not fetch weather data. Please enter manually."}), 400


@app.route("/favicon.ico")
def favicon():
    return send_from_directory(os.path.join(app.root_path, "static"), "favicon.ico", mimetype="image/vnd.microsoft.icon")


@app.route("/set-lang/<lang>")
def set_lang(lang):
    if lang in ["en", "hi", "od"]:
        session["lang"] = lang
    return redirect(request.referrer or url_for("index"))


@app.errorhandler(404)
def page_not_found(e):
    lang_code = get_lang()
    lang = load_lang(lang_code)
    return render_template("error.html", message="Page not found.", lang=lang, lang_code=lang_code), 404

@app.errorhandler(500)
def server_error(e):
    lang_code = get_lang()
    lang = load_lang(lang_code)
    return render_template("error.html", message="Internal server error.", lang=lang, lang_code=lang_code), 500


if __name__ == "__main__":
    app.run(debug=True)
