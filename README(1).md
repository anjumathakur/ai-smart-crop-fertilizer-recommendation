# AI-Based Smart Crop and Fertilizer Recommendation System

A Flask + scikit-learn portfolio demo that predicts a crop from soil and climate inputs, explains a few signals behind the prediction, and provides transparent N-P-K guidance. It can optionally retrieve current weather and today's precipitation from Open-Meteo.

## Features

- Random Forest crop classifier using nitrogen, phosphorus, potassium, temperature, humidity, pH and rainfall.
- Simple explanation showing how the entered values compare with the demo profile for the predicted crop.
- Global feature-importance summary from the trained model.
- Rule-based N-P-K guidance with a visible caution.
- Optional live weather lookup using latitude and longitude (Open-Meteo; no API key).
- Flask web interface and a health endpoint.

## Run locally

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. The health endpoint is http://127.0.0.1:5000/health.

## Run tests

```bash
pytest -q
```

## Dataset and limitations

**Important:** `data/crop_training_data.csv` is a small, synthetic, illustrative dataset generated for demonstrating the ML workflow. It is not a validated agricultural dataset and the model's confidence is not a measure of real-world agronomic accuracy. The nutrient target ranges in `crop_advisor/fertilizer.py` are also illustrative heuristics, not fertilizer dosage instructions. Use verified local agricultural data, a soil test, and qualified local guidance before making real farming decisions.

Live weather is optional. When enabled, Open-Meteo values replace the manually entered temperature, humidity and rainfall fields for that request. An internet connection is required for this feature.

## Suggested GitHub repository description

`Flask and scikit-learn crop recommendation demo with explainable predictions, N-P-K guidance, and optional Open-Meteo weather integration.`

## Tech stack

Python · Flask · pandas · scikit-learn · Random Forest · Open-Meteo API · HTML · CSS · pytest
