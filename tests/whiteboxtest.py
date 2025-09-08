# gray_box_test.py
import joblib
import pandas as pd

# Load the model (you must save your model to a .pkl or .sav file)
model = joblib.load("pcos_model.pkl")

def test_gray_box_model_input_shape():
    # Input must match training feature shape
    input_df = pd.DataFrame([{
        "weight": 65,
        "hair_growth": 1,
        "cycle_length": 28,
        "skin_darkening": 0,
        "acne": 1,
        "hair_fall": 1,
        "fast_food": 0
    }])
    
    # Check if prediction works
    prediction = model.predict(input_df)
    assert prediction in [0, 1]  # Assuming 0 = No PCOD, 1 = PCOD

def test_gray_box_invalid_input():
    # Missing required columns
    input_df = pd.DataFrame([{"weight": 65}])
    try:
        model.predict(input_df)
        assert False, "Model should fail with missing columns"
    except ValueError:
        pass  # Expected
