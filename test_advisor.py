from crop_advisor.fertilizer import fertilizer_advice
from crop_advisor.model import train_model, FEATURES


def test_model_trains_and_predicts_a_known_demo_row():
    model, frame = train_model()
    row = frame[FEATURES].iloc[[0]]
    prediction = model.predict(row)[0]
    assert prediction in set(frame["crop"])


def test_fertilizer_returns_three_nutrient_notes():
    advice = fertilizer_advice("rice", {"nitrogen": 10, "phosphorus": 40, "potassium": 40})
    assert len(advice) == 3
    assert "Nitrogen" in advice[0]
