# white_box_test.py
from app_utils import get_health_tips, get_model_input_fields

def test_health_tip_logic():
    input_data = {
        "weight": 65,
        "cycle_length": 40,
        "hair_fall": 1,
        "acne": 0
    }
    tips = get_health_tips(input_data)
    assert any("cycle length" in tip.lower() for tip in tips)
    assert any("hair fall" in tip.lower() for tip in tips)

def test_model_input_field_names():
    expected_fields = ['weight', 'hair_growth', 'cycle_length', 'skin_darkening', 'acne', 'hair_fall', 'fast_food']
    assert set(get_model_input_fields()) == set(expected_fields)
