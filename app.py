import base64
import html
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Duckie | Student Result Predictor",
    page_icon="🐥",
    layout="wide",
    initial_sidebar_state="collapsed",
)


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "student_result_model.joblib"


# --------------------------------------------------
# MODEL AND ASSETS
# --------------------------------------------------
@st.cache_resource
def load_model():
    """Load the trained model once and reuse it across Streamlit reruns."""
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Model file is missing: {MODEL_PATH.name}. "
            "Place it in the same directory as app.py."
        )
    return joblib.load(MODEL_PATH)


def load_gif_data(filename: str) -> str:
    """Return a local GIF as a base64 data URL, or an empty string."""
    asset_path = BASE_DIR / filename
    if not asset_path.is_file():
        return ""

    encoded = base64.b64encode(asset_path.read_bytes()).decode("ascii")
    return f"data:image/gif;base64,{encoded}"


PASS_GIF = load_gif_data("duck_pass.gif")
FAIL_GIF = load_gif_data("duck_fail.gif")


# --------------------------------------------------
# STYLING
# --------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Nunito:wght@700;800;900&display=swap');

    :root {
        --ink: #30251f;
        --muted: #786b62;
        --brown: #65432f;
        --peach: #f4c7a5;
        --cream: #fffaf3;
        --green: #648b58;
        --line: #eadfd3;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        color: var(--ink);
    }

    .stApp {
        background:
            radial-gradient(circle at 8% 5%, rgba(246, 211, 181, .42), transparent 28%),
            radial-gradient(circle at 94% 18%, rgba(220, 231, 205, .52), transparent 25%),
            #fbf8f2;
    }

    .block-container {
        max-width: 1080px;
        padding-top: 2.2rem;
        padding-bottom: 2.8rem;
    }

    #MainMenu, footer { visibility: hidden; }
    [data-testid="stHeader"] { background: transparent; }

    .hero {
        position: relative;
        overflow: hidden;
        padding: 2.5rem 2rem;
        border: 1px solid rgba(101, 67, 47, .12);
        border-radius: 28px;
        background: linear-gradient(125deg, #fff4e7 0%, #fffaf4 55%, #f2f6e9 100%);
        box-shadow: 0 16px 45px rgba(76, 54, 38, .07);
        text-align: center;
        margin-bottom: 1.6rem;
    }

    .hero:after {
        content: "✦";
        position: absolute;
        right: 8%;
        top: 12%;
        color: rgba(101, 67, 47, .16);
        font-size: 3rem;
    }

    .hero-kicker {
        color: #8c674f;
        font-size: .76rem;
        font-weight: 800;
        letter-spacing: .18em;
        text-transform: uppercase;
    }

    .hero h1 {
        margin: .45rem 0 .55rem;
        color: var(--brown);
        font-family: 'Nunito', sans-serif;
        font-size: clamp(2.1rem, 5vw, 3.35rem);
        font-weight: 900;
        letter-spacing: -.045em;
    }

    .hero p {
        max-width: 560px;
        margin: 0 auto;
        color: #806e60;
        font-size: 1rem;
        line-height: 1.7;
    }

    .section-title {
        margin: .6rem 0 .35rem;
        color: var(--brown);
        font-family: 'Nunito', sans-serif;
        font-size: 1.35rem;
        font-weight: 900;
    }

    .section-subtitle {
        margin-bottom: 1.1rem;
        color: var(--muted);
        font-size: .92rem;
    }

    .panel {
        padding: 1.35rem 1.45rem;
        border: 1px solid var(--line);
        border-radius: 22px;
        background: rgba(255, 255, 255, .82);
        box-shadow: 0 10px 28px rgba(76, 54, 38, .045);
    }

    .panel-label {
        color: #9a755c;
        font-size: .72rem;
        font-weight: 800;
        letter-spacing: .13em;
        text-transform: uppercase;
    }

    div[data-testid="stNumberInput"] label {
        color: #554237 !important;
        font-weight: 700 !important;
    }

    div[data-testid="stNumberInput"] input {
        border: 1px solid #e6d7c9 !important;
        border-radius: 12px !important;
        background: #fffdf9 !important;
    }

    div[data-testid="stNumberInput"] input:focus {
        border-color: #9b765d !important;
        box-shadow: 0 0 0 2px rgba(155, 118, 93, .12) !important;
    }

    .stButton > button, div[data-testid="stFormSubmitButton"] > button {
        min-height: 3.05rem;
        border: 1px solid #557448;
        border-radius: 13px;
        background: #668a59;
        color: white;
        font-weight: 800;
        transition: all .18s ease;
    }

    .stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
        border-color: #46613c;
        background: #557849;
        color: white;
        transform: translateY(-1px);
        box-shadow: 0 7px 18px rgba(85, 120, 73, .18);
    }

    .result-card {
        margin-top: 1.2rem;
        padding: 1.8rem;
        border: 1px solid var(--line);
        border-radius: 22px;
        background: #fffefa;
        box-shadow: 0 12px 30px rgba(76, 54, 38, .06);
        text-align: center;
    }

    .result-card.pass { border-color: #c8ddbd; }
    .result-card.fail { border-color: #edc9c4; }

    .result-title {
        margin: .5rem 0;
        color: var(--brown);
        font-family: 'Nunito', sans-serif;
        font-size: 1.65rem;
        font-weight: 900;
    }

    .result-value {
        display: inline-block;
        margin: .25rem 0;
        padding: .45rem 1.1rem;
        border-radius: 999px;
        background: #f3eee6;
        color: #594332;
        font-size: 1.15rem;
        font-weight: 800;
    }

    .result-note {
        margin-top: .55rem;
        color: var(--muted);
        font-size: .92rem;
    }

    .duck-gif {
        width: min(190px, 65%);
        max-height: 190px;
        object-fit: contain;
    }

    .footer-note {
        padding-top: 1.8rem;
        color: #96877a;
        font-size: .82rem;
        text-align: center;
    }

    @media (max-width: 640px) {
        .block-container { padding: 1rem .85rem 2rem; }
        .hero { padding: 2rem 1rem; border-radius: 20px; }
        .panel { padding: 1rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.markdown(
    """
    <section class="hero">
        <div class="hero-kicker">A little progress, every day</div>
        <h1>Meet Duckie 🐥</h1>
        <p>Your friendly study companion. Add your academic details
        and get an estimate of your result from the prediction model.</p>
    </section>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# INPUT FORM
# --------------------------------------------------
st.markdown('<div class="section-title">Your academic snapshot</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-subtitle">Enter your latest details below. All fields are required for a prediction.</div>',
    unsafe_allow_html=True,
)

with st.form("prediction_form", border=False):
    st.markdown('<div class="panel-label">Learning habits</div>', unsafe_allow_html=True)
    left, right = st.columns(2)

    with left:
        study_hours = st.number_input(
            "📚 Study hours per day",
            min_value=0.0,
            max_value=24.0,
            value=5.0,
            step=0.5,
            help="Your average number of study hours per day.",
        )

    with right:
        attendance = st.number_input(
            "📅 Attendance (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0,
            step=1.0,
        )

    st.markdown('<div class="panel-label">Academic performance</div>', unsafe_allow_html=True)
    left, right = st.columns(2)

    with left:
        assignment_score = st.number_input(
            "📝 Assignment score",
            min_value=0.0,
            max_value=100.0,
            value=70.0,
            step=1.0,
        )

    with right:
        cgpa = st.number_input(
            "⭐ Previous CGPA",
            min_value=0.0,
            max_value=10.0,
            value=7.0,
            step=0.1,
        )

    st.markdown("")
    predict_button = st.form_submit_button(
        "🐥  Predict my result",
        use_container_width=True,
    )


# --------------------------------------------------
# PREDICTION
# --------------------------------------------------
if predict_button:
    input_data = pd.DataFrame(
        [
            {
                "Study_Hours": study_hours,
                "Attendance": attendance,
                "Assignment_Score": assignment_score,
                "CGPA_3": cgpa,
            }
        ],
        columns=["Study_Hours", "Attendance", "Assignment_Score", "CGPA_3"],
    )

    try:
        with st.spinner("Duckie is checking your academic snapshot..."):
            model = load_model()
            prediction = model.predict(input_data)

        if prediction is None or len(prediction) == 0:
            st.error("The model did not return a result. Please try again.")
        else:
            result = str(prediction[0]).strip()
            normalized_result = result.casefold()

            pass_labels = {"pass", "passed", "success", "successful"}
            fail_labels = {"fail", "failed", "not pass", "not passed", "unsuccessful"}

            if normalized_result in pass_labels:
                result_class = "pass"
                heading = "You did it! Keep going 🌟"
                note = "Your model prediction indicates a pass. Keep building on your progress."
                result_gif = PASS_GIF
            elif normalized_result in fail_labels:
                result_class = "fail"
                heading = "Every setback is a setup 💛"
                note = "Your model prediction indicates a fail. Use this as a chance to plan your next step."
                result_gif = FAIL_GIF
            else:
                result_class = ""
                heading = "Prediction complete"
                note = "Here is the result returned by the prediction model."
                result_gif = ""

            safe_result = html.escape(result)
            safe_heading = html.escape(heading)
            safe_note = html.escape(note)

            gif_html = (
                f'<img class="duck-gif" src="{result_gif}" alt="Duckie result animation">'
                if result_gif
                else '<div style="font-size:3.5rem" role="img" aria-label="Duck">🐥</div>'
            )

            st.markdown(
                f"""
                <div class="result-card {result_class}">
                    {gif_html}
                    <div class="result-title">{safe_heading}</div>
                    <div class="result-value">{safe_result}</div>
                    <div class="result-note">{safe_note}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if result_class == "pass":
                st.balloons()

            st.caption(
                "This is a machine-learning estimate, not an official academic result."
            )

    except FileNotFoundError as error:
        st.error(str(error))
    except Exception:
        st.error(
            "Duckie could not generate a prediction. Please check that the model "
            "file and its expected input features are available, then try again."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown(
    '<div class="footer-note">Made with care and a little help from Duckie 🐥</div>',
    unsafe_allow_html=True,
)
