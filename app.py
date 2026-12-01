import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
import base64

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Duckie | Student Result Predictor",
    page_icon="🐥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# LOAD MODEL
# Keep this section because it is required for real predictions.
# Put student_result_model.joblib in the same folder as this file.
# --------------------------------------------------
@st.cache_resource
def load_model():
    return joblib.load("student_result_model.joblib")

# --------------------------------------------------
# BACKGROUND IMAGE
# Keep study_background.png in the same folder as app.py.
# --------------------------------------------------
def get_asset_data(filename):
    asset_path = Path(__file__).parent / filename
    if not asset_path.exists():
        return ""
    encoded = base64.b64encode(asset_path.read_bytes()).decode()
    return f"data:image/gif;base64,{encoded}"

background_url = get_asset_data("study_background.gif")
pass_gif = get_asset_data("duck_pass.gif")
fail_gif = get_asset_data("duck_fail.gif")

# --------------------------------------------------
# CUSTOM THEME
# --------------------------------------------------
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');

    :root {{
        --ink: #5a3527;
        --brown: #704632;
        --peach: #f6c9ad;
        --cream: #fff8ee;
        --yellow: #ffdf78;
        --pink: #f6b7b5;
        --green: #79a96b;
    }}

    .stApp {{
        background:
            linear-gradient(rgba(255, 247, 235, 0.78), rgba(255, 247, 235, 0.86)),
            url("{background_url}") center center / cover fixed;
        color: var(--ink);
        font-family: 'Nunito', sans-serif;
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    .block-container {{
        max-width: 1120px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }}

    #MainMenu, footer {{ visibility: hidden; }}

    /* Main title */
    .hero {{
        background: rgba(255, 250, 241, 0.94);
        border: 3px solid var(--brown);
        border-radius: 24px;
        box-shadow: 0 7px 0 rgba(90, 53, 39, 0.18);
        padding: 24px 18px;
        text-align: center;
        margin-bottom: 22px;
    }}

    .duck-icon {{
        font-size: 42px;
        line-height: 1.2;
        margin-bottom: 4px;
    }}

    .hero h1 {{
        color: var(--brown);
        font-size: clamp(28px, 4vw, 44px);
        font-weight: 900;
        margin: 0;
        letter-spacing: 0.5px;
    }}

    .hero p {{
        color: #9b674d;
        font-size: 15px;
        font-weight: 800;
        margin: 7px 0 0;
    }}

    .section-heading {{
        color: var(--brown);
        font-size: 19px;
        font-weight: 900;
        margin: 4px 0 12px;
    }}

    .soft-card {{
        background: rgba(255, 251, 245, 0.94);
        border: 2px solid #8a5b43;
        border-radius: 20px;
        box-shadow: 0 5px 0 rgba(90, 53, 39, 0.13);
        padding: 20px;
        margin-bottom: 16px;
    }}

    .soft-card h3 {{
        color: #87533b;
        font-size: 18px;
        font-weight: 900;
        margin: 0 0 7px;
    }}

    .soft-card p {{
        color: #76513f;
        font-size: 14px;
        line-height: 1.55;
        margin: 0;
    }}

    /* Input labels and fields */
    div[data-testid="stNumberInput"] label {{
        color: var(--ink) !important;
        font-weight: 800 !important;
        font-family: 'Nunito', sans-serif !important;
    }}

    div[data-testid="stNumberInput"] input {{
        background: #fffdf9 !important;
        color: #563a2c !important;
        border: 2px solid #d8ad91 !important;
        border-radius: 12px !important;
        font-family: 'Nunito', sans-serif !important;
    }}

    div[data-testid="stNumberInput"] button {{
        color: #704632 !important;
        border-color: #d8ad91 !important;
    }}

    /* Predict button */
    .stButton > button {{
        background: #82a96f;
        color: white;
        border: 2px solid #557748;
        border-radius: 14px;
        box-shadow: 0 4px 0 #557748;
        font-family: 'Nunito', sans-serif;
        font-size: 16px;
        font-weight: 900;
        padding: 12px 18px;
        width: 100%;
        transition: 0.15s ease;
    }}

    .stButton > button:hover {{
        background: #719b60;
        color: white;
        border-color: #557748;
        transform: translateY(-2px);
    }}

    /* Result cards */
    .result-card {{
        background: rgba(255, 251, 245, 0.97);
        border: 3px solid #8a5b43;
        border-radius: 22px;
        box-shadow: 0 6px 0 rgba(90, 53, 39, 0.16);
        padding: 24px 18px;
        text-align: center;
        margin-top: 18px;
    }}

    .result-card.pass {{ border-color: #79a96b; }}
    .result-card.fail {{ border-color: #e28f8b; }}
    .result-gif {{
        display: block;
        width: min(230px, 75%);
        max-height: 230px;
        object-fit: contain;
        margin: 0 auto 10px;
        border-radius: 14px;
    }}
    .result-title {{
        color: var(--brown);
        font-size: 25px;
        font-weight: 900;
        margin: 8px 0;
    }}
    .result-value {{
        color: #80523b;
        font-size: 22px;
        font-weight: 900;
        overflow-wrap: anywhere;
    }}
    .result-note {{
        color: #8c6955;
        font-size: 14px;
        margin-top: 9px;
    }}

    .footer-note {{
        text-align: center;
        color: #80563f;
        font-size: 14px;
        font-weight: 800;
        margin-top: 24px;
        padding: 12px;
    }}

    @media (max-width: 768px) {{
        .block-container {{ padding: 1rem 1rem 2rem; }}
        .hero {{ padding: 20px 12px; }}
        .soft-card {{ padding: 16px; }}
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="duck-icon">🐥</div>
        <h1>Duckie Student Predictor</h1>
        <p>A little progress every day adds up to big achievements ✨</p>
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# INPUTS + HELPFUL SIDE PANEL
# --------------------------------------------------
left, right = st.columns([1.35, 1], gap="large")

with left:
    st.markdown('<div class="section-heading">📝 Your Academic Details</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="soft-card">
            <h3>Let's check your progress!</h3>
            <p>Enter your current academic details and let Duckie predict your result.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.form("prediction_form"):
        study_hours = st.number_input(
            "📚 Study hours per day",
            min_value=0.0, max_value=24.0, value=5.0, step=0.5
        )
        attendance = st.number_input(
            "📅 Attendance (%)",
            min_value=0.0, max_value=100.0, value=75.0, step=1.0
        )
        assignment_score = st.number_input(
            "📝 Assignment score",
            min_value=0.0, max_value=100.0, value=70.0, step=1.0
        )
        cgpa = st.number_input(
            "⭐ Previous CGPA",
            min_value=0.0, max_value=10.0, value=7.0, step=0.1
        )
        predict_button = st.form_submit_button(
            "🐥 Predict my result",
            use_container_width=True
        )

with right:
    st.markdown('<div class="section-heading">🌷 Your Study Corner</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="soft-card">
            <h3>Today's little goals</h3>
            <p>☐ Plan a focused study session<br>
            ☐ Complete one assignment<br>
            ☐ Revise something you learned<br>
            ☐ Take a well-deserved break</p>
        </div>
        <div class="soft-card">
            <h3>A note from Duckie 💛</h3>
            <p>Your predicted result is only an estimate. Keep learning, ask questions, and remember that one result never defines your potential.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# --------------------------------------------------
# PREDICTION
# --------------------------------------------------
if predict_button:
    try:
        model = load_model()

        input_data = pd.DataFrame([{
            "Study_Hours": study_hours,
            "Attendance": attendance,
            "Assignment_Score": assignment_score,
            "CGPA_3": cgpa
        }])

        prediction = model.predict(input_data)
        result = str(prediction[0])
        normalized_result = result.strip().lower()

        # Only choose a celebratory/sad state when the model label is recognizable.
        fail_labels = {"fail", "failed", "not pass", "not passed", "unsuccessful"}
        pass_labels = {"pass", "passed", "success", "successful"}

        if normalized_result in pass_labels:
            result_class = "pass"
            duck_image = pass_gif
            heading = "You did it!"
            note = "Keep shining — every step forward counts! 💛"
        elif normalized_result in fail_labels:
            result_class = "fail"
            duck_image = fail_gif
            heading = "Don't give up!"
            note = "This is just one prediction, not the end of your story. You can keep improving. 💗"
        else:
            result_class = ""
            duck_image = ""
            heading = "Prediction complete!"
            note = "Your model returned the result below."

        gif_html = (
            f'<img class="result-gif" src="{duck_image}" alt="Duckie result animation">'
            if duck_image else '<div class="result-gif">🐥</div>'
        )

        st.markdown(
            f"""
            <div class="result-card {result_class}">
                {gif_html}
                <div class="result-title">{heading}</div>
                <div class="result-value">{result}</div>
                <div class="result-note">{note}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if result_class == "pass":
            st.balloons()

    except FileNotFoundError:
        st.error(
            "Model file not found. Place student_result_model.joblib "
            "in the same folder as app.py."
        )
    except Exception as error:
        st.error(f"Could not generate the prediction: {error}")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown(
    '<div class="footer-note">Made with 💛 and a little help from Duckie</div>',
    unsafe_allow_html=True
)
