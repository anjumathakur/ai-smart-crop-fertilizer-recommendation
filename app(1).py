from flask import Flask, flash, render_template, request

from crop_advisor.fertilizer import fertilizer_advice
from crop_advisor.model import FEATURES, explain_prediction, train_model
from crop_advisor.weather import get_current_weather

app = Flask(__name__)
app.secret_key = "local-demo-secret-change-before-deployment"
MODEL, TRAINING_FRAME = train_model()

DEFAULTS = {
    "nitrogen": 60, "phosphorus": 45, "potassium": 40,
    "temperature": 25, "humidity": 70, "ph": 6.5, "rainfall": 100,
}


def parse_number(form, key, minimum, maximum):
    value = float(form.get(key, DEFAULTS[key]))
    if not minimum <= value <= maximum:
        raise ValueError(f"{key.title()} must be between {minimum} and {maximum}.")
    return value


@app.get("/")
def index():
    return render_template("index.html", defaults=DEFAULTS, result=None)


@app.post("/recommend")
def recommend():
    try:
        values = {
            "nitrogen": parse_number(request.form, "nitrogen", 0, 200),
            "phosphorus": parse_number(request.form, "phosphorus", 0, 200),
            "potassium": parse_number(request.form, "potassium", 0, 250),
            "temperature": parse_number(request.form, "temperature", -5, 55),
            "humidity": parse_number(request.form, "humidity", 0, 100),
            "ph": parse_number(request.form, "ph", 0, 14),
            "rainfall": parse_number(request.form, "rainfall", 0, 1500),
        }
        weather_note = None
        if request.form.get("use_weather") == "yes":
            latitude = float(request.form.get("latitude", ""))
            longitude = float(request.form.get("longitude", ""))
            if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
                raise ValueError("Enter valid latitude (-90 to 90) and longitude (-180 to 180).")
            weather = get_current_weather(latitude, longitude)
            values.update({
                "temperature": weather["temperature"],
                "humidity": weather["humidity"],
                "rainfall": weather["rainfall"],
            })
            weather_note = weather["label"]

        row = [[values[feature] for feature in FEATURES]]
        crop = str(MODEL.predict(row)[0])
        probabilities = MODEL.predict_proba(row)[0]
        confidence = float(max(probabilities))
        explanations, top_features = explain_prediction(MODEL, TRAINING_FRAME, values, crop)
        result = {
            "crop": crop.title(),
            "confidence": confidence,
            "fertilizer": fertilizer_advice(crop, values),
            "explanations": explanations,
            "top_features": top_features,
            "weather_note": weather_note,
            "values": values,
        }
        return render_template("index.html", defaults=DEFAULTS, result=result)
    except (ValueError, TypeError) as exc:
        flash(str(exc), "error")
    except Exception as exc:
        # Weather/network errors are surfaced without interrupting manual mode.
        flash(f"Could not complete the recommendation: {exc}", "error")
    return render_template("index.html", defaults=DEFAULTS, result=None), 400


@app.get("/health")
def health():
    return {"status": "ok", "model": "RandomForestClassifier", "demo_data": True}


if __name__ == "__main__":
    app.run(debug=True)
