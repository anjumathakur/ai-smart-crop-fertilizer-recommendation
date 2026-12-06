"""Transparent rule-based fertilizer guidance for the demo."""

# Illustrative ranges only; they are not a substitute for a local soil test.
TARGETS = {
    "rice": {"nitrogen": (70, 110), "phosphorus": (30, 55), "potassium": (30, 60)},
    "maize": {"nitrogen": (75, 120), "phosphorus": (35, 60), "potassium": (30, 60)},
    "chickpea": {"nitrogen": (15, 40), "phosphorus": (35, 65), "potassium": (20, 45)},
    "kidneybeans": {"nitrogen": (15, 40), "phosphorus": (35, 65), "potassium": (20, 45)},
    "cotton": {"nitrogen": (60, 100), "phosphorus": (30, 55), "potassium": (35, 70)},
    "banana": {"nitrogen": (80, 130), "phosphorus": (25, 50), "potassium": (90, 150)},
    "mango": {"nitrogen": (40, 80), "phosphorus": (20, 45), "potassium": (35, 70)},
    "watermelon": {"nitrogen": (45, 85), "phosphorus": (30, 55), "potassium": (45, 85)},
}


def fertilizer_advice(crop, values):
    crop_key = crop.lower()
    targets = TARGETS.get(crop_key, TARGETS["maize"])
    advice = []
    for nutrient in ("nitrogen", "phosphorus", "potassium"):
        low, high = targets[nutrient]
        value = float(values[nutrient])
        label = nutrient.title()
        if value < low:
            advice.append(f"{label}: below the illustrative {crop_key} range. Review a soil-test-based {label.lower()} source with a local agronomist.")
        elif value > high:
            advice.append(f"{label}: above the illustrative {crop_key} range. Avoid adding more without a soil test.")
        else:
            advice.append(f"{label}: within the illustrative {crop_key} range; maintain and monitor soil levels.")
    return advice
