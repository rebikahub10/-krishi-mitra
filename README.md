# Krishi Mitra (कृषि मित्र) 🌾

Turning Soil Data into Smart Decisions. Krishi Mitra is a smart agriculture assistant built to help Indian farmers optimize crop selection and project yields using Machine Learning.

## 🚀 Features
- **Crop Recommendation**: Predict the best crop based on Nitrogen (N), Phosphorus (P), Potassium (K), Temperature, Humidity, pH, and Rainfall.
- **Yield Prediction**: Estimate production (kg/acre) based on State, Season, and Crop type.
- **Fertilizer Advice**: Rule-based recommendations to balance soil nutrients.
- **Multilingual Support**: Available in **English**, **Hindi (हिंदी)**, and **Odia (ଓଡ଼ିଆ)**.
- **Weather Integration**: Auto-fills climate data using the OpenWeatherMap API.
- **Model Comparison Dashboard**: Insightful analytics into the performance of different ML models.

## 🛠️ Tech Stack
- **Backend**: Flask (Python)
- **Machine Learning**: Scikit-Learn, Joblib, NumPy, Pandas
- **Frontend**: Vanilla HTML5, CSS3 (Glassmorphism), JavaScript (ES6+), Chart.js
- **API**: OpenWeatherMap

## 📂 Project Structure
```text
krishi-mitra/
├── app.py              # Main Flask application
├── config.py           # API keys and Configuration
├── lang/               # i18n Translation files (en, hi, od)
├── models/             # Pre-trained .pkl model files (Required)
├── static/             # CSS, JS, and Images
└── templates/          # Jinja2 HTML templates
```

## ⚙️ Installation & Setup

### 1. Pre-requisites
> [!IMPORTANT]
> **Pre-trained Models Required**: This application requires `.pkl` model files (crop_model, yield_model, and encoders) in the `models/` directory. These must be generated from the project's Google Colab notebooks before the app can function correctly.

### 2. Install Dependencies
Create a virtual environment and install the required packages:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configuration
Create a `config.py` file (if not already present) and add your OpenWeatherMap API key:
```python
SECRET_KEY = "your-secret-key"
SQLALCHEMY_DATABASE_URI = "sqlite:///users.db"
WEATHER_API_KEY = "your-openweathermap-api-key"
```

### 4. Run Locally
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your browser.

## 👤 Development
- **Version**: 2.0
- **Course**: Minor Project-II
- **Department**: Computer Science and Engineering (CSE)
