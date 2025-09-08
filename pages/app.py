import streamlit as st
import joblib
import numpy as np

# --- Auth Check ---
if not st.session_state.get("logged_in", False):
    st.warning("You must log in first.")
    st.stop()

# --- Load Models and Features ---
model_light = joblib.load("models/pcod_model_light.pkl")
model_full = joblib.load("models/pcod_model_full.pkl")
light_features = joblib.load("models/light_features.pkl")
full_features = joblib.load("models/full_features.pkl")

# --- Medical term explanations with normal ranges ---
medical_explanations = {
    "FSH (IU/L)": {
        "desc": "🌱 Follicle Stimulating Hormone – Supports egg development and regulates the menstrual cycle.",
        "normal_range": "🧭 Normal: 4.7 – 21.5 IU/L (varies by menstrual phase)"
    },
    "LH (IU/L)": {
        "desc": "💥 Luteinizing Hormone – Triggers ovulation and helps maintain reproductive health.",
        "normal_range": "🧭 Normal: 5 – 20 IU/L (varies by cycle phase)"
    },
    "TSH (mIU/L)": {
        "desc": "🦋 Thyroid Stimulating Hormone – Controls thyroid function and affects metabolism and menstruation.",
        "normal_range": "🧭 Normal: 0.4 – 4.0 mIU/L"
    },
    "PRL (ng/mL)": {
        "desc": "🧠 Prolactin – Involved in milk production; high levels can disrupt ovulation.",
        "normal_range": "🧭 Normal: 4.0 – 23.0 ng/mL"
    },
    "AMH (ng/mL)": {
        "desc": "🧬 Anti-Müllerian Hormone – Reflects ovarian reserve and fertility potential.",
        "normal_range": "🧭 Normal: 1.0 – 4.0 ng/mL"
    },
    "Cycle length (days)": {
        "desc": "📅 Menstrual Cycle Length – Total days between the start of two periods.",
        "normal_range": "🧭 Normal: 21 – 35 days"
    },
    "Cycle(R/I)": {
        "desc": "🔁 Cycle Regularity – 'R' for Regular, 'I' for Irregular; irregularity may indicate hormonal imbalance.",
        "normal_range": "🧭 Regular cycles are predictable and consistent."
    }
  
}


# --- Utility Functions ---
def get_health_tips(input_data):
    tips = []
    if input_data.get("Fast food (Y/N)", 0) == 1:
        tips.append("🍔 Avoid fast food. Choose home-cooked, low-carb meals.")
    if input_data.get("Reg.Exercise(Y/N)", 1) == 0:
        tips.append("🏃 Exercise regularly – at least 30 minutes a day.")
    if input_data.get("Weight gain(Y/N)", 0) == 1:
        tips.append("⚖️ Try a diet plan to manage weight effectively.")
    if input_data.get("Hair loss(Y/N)", 0) == 1:
        tips.append("🧴 Visit a dermatologist for hair-related concerns.")
    return tips or ["🌟 You're doing great! Keep maintaining a healthy lifestyle."]

def get_prevention_tips():
    return [
        "🍎 Eat a balanced, low-carb diet.",
        "🧘 Practice mindfulness or yoga.",
        "😴 Maintain a regular sleep schedule (7–8 hours).",
        "🚭 Avoid smoking and reduce alcohol intake.",
        "💧 Stay hydrated throughout the day."
    ]

def get_test_recommendations():
    return [
        "🩸 Hormonal panel: FSH, LH, TSH, PRL, AMH",
        "🧪 Blood sugar and insulin levels",
        "📟 Ultrasound for follicle analysis"
    ]

# --- Page Config ---
st.set_page_config(page_title="PCOD Detection", layout="wide")

# --- Light & Clean CSS ---
st.markdown("""
    <style>
    body, .main {
        background-color: white;
        color: #333333;
        font-family: 'Segoe UI', sans-serif;
    }

    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 6px;
        padding: 8px 16px;
        font-weight: 500;
        font-size: 16px;
    }

    .stSelectbox label, .stNumberInput label {
        color: #2f4f4f;
        font-weight: 600;
    }

    .stRadio > div {
        flex-direction: row;
        justify-content: center;
    }

    h1, h2, h3, .stMarkdown {
        color: #2e2e2e;
    }

    .css-1aumxhk {
        padding: 1rem 2rem;
        background-color: #f6f6f6;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# --- Title Section ---
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>🩺 PCOD Detection & Health Advisor</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 17px;'>Empowering women's health through smart, AI-driven insights</p>", unsafe_allow_html=True)
st.write("")

# --- Mode Selection ---
option = st.radio("👉 Choose Your Checkup Mode", ["Self Check", "Clinic Check"], horizontal=True)

user_input = {}

if option == "Self Check":
    st.subheader("🙎🏻‍♀️ Self Check - General Inputs")
    with st.form("self_check_form"):
        for field in light_features:
            if "(Y/N)" in field:
                user_input[field] = st.selectbox(field, ["N", "Y"], key=field) == "Y"
            elif "Cycle(R/I)" in field:
                user_input[field] = st.selectbox(field, ["R", "I"], key=field) == "R"
            else:
                user_input[field] = st.number_input(field, min_value=0.0, key=field)
        submitted = st.form_submit_button("🔍 Predict")

    if submitted:
        input_array = np.array([[user_input[f] for f in light_features]])
        prediction = model_light.predict(input_array)[0]

        if prediction:
            st.success("✅ PCOD Detected")
            st.subheader("💡 Personalized Health Tips")
            for tip in get_health_tips(user_input):
                st.markdown(f"- {tip}")
            st.subheader("🧪 Recommended Diagnostic Tests")
            for test in get_test_recommendations():
                st.markdown(f"- {test}")
        else:
            st.success("❌ PCOD Not Detected")
            st.subheader("🙂 You're on the right track! Here are some general tips:")
            for tip in get_prevention_tips():
                st.markdown(f"- {tip}")

else:
    st.subheader("🏥 Clinic Check - Detailed Inputs")
    with st.form("clinic_check_form"):
        for field in full_features:
            info = medical_explanations.get(field)
            if info:
                explanation = f"{info['desc']} {info['normal_range']}"
                label_html = f"""<span style="font-weight:600;">{field}</span> <span title="{explanation}" style="cursor:help;">ℹ️</span>"""
                st.markdown(label_html, unsafe_allow_html=True)
            else:
                st.markdown(f"**{field}**")

            if "(Y/N)" in field:
                user_input[field] = st.selectbox("", ["N", "Y"], key=field) == "Y"
            elif "Cycle(R/I)" in field:
                user_input[field] = st.selectbox("", ["R", "I"], key=field) == "R"
            else:
                user_input[field] = st.number_input("", min_value=0.0, key=field)
        submitted = st.form_submit_button("🔍 Predict")

    if submitted:
        input_array = np.array([[user_input[f] for f in full_features]])
        prediction = model_full.predict(input_array)[0]

        if prediction:
            st.success("✅ PCOD Detected")
            st.subheader("👩🏻‍⚕️Please Consult a Doctor for Further Advice")
            st.subheader("💡 Recommended Health Actions")
            for tip in get_health_tips(user_input):
                st.markdown(f"- {tip}")
        else:
            st.success("❌ PCOD Not Detected")
            st.subheader("😊 You're doing great! Continue with these healthy habits:")
            for tip in get_prevention_tips():
                st.markdown(f"- {tip}")

    # Glossary with normal ranges
    with st.expander("📖 What do these medical terms mean?"):
        for term, info in medical_explanations.items():
            st.markdown(f"**{term}**: {info['desc']}  \n{info['normal_range']}")

