# black_box_test.py
import requests

def test_black_box_prediction_api():
    # Simulating a 'Self Check' form submission
    user_input = {
        "weight": 65,
        "hair_growth": 1,
        "cycle_length": 28,
        "skin_darkening": 0,
        "acne": 1,
        "hair_fall": 1,
        "fast_food": 0
    }

    response = requests.post("http://localhost:8501/predict", json=user_input)

    assert response.status_code == 200
    assert "PCOD" in response.json()["result"] or "No PCOD" in response.json()["result"]
