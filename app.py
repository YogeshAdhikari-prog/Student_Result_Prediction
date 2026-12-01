import streamlit as st
import pandas as pd
import joblib

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Student Result Prediction",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# LOAD MODEL
# --------------------------------------------------

@st.cache_resource
def load_model():
    return joblib.load("student_result_model.joblib")


model = load_model()

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main application background */

.stApp {
    background-color: #101c2a;
    color: #f3e9d2;
    font-family: 'Courier New', monospace;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1250px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

/* Hide Streamlit branding */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* Main pixel-style header */

.hero {
    background: #202d40;
    border: 4px solid #080e18;
    box-shadow: 0 6px 0 #080e18;
    padding: 30px 20px;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: clamp(25px, 4vw, 46px);
    color: #ffffff;
    font-weight: 900;
    letter-spacing: 2px;
    margin: 0;
    text-shadow: 3px 3px #53647c;
}

.hero p {
    color: #ffd166;
    font-size: 14px;
    letter-spacing: 2px;
    margin-top: 12px;
    font-weight: bold;
}

.hero .heart {
    color: #ff6b8a;
    font-size: 22px;
    margin-top: 8px;
}

/* Section headings */

.section-title {
    background: #31465d;
    color: #ffffff;
    border: 3px solid #080e18;
    box-shadow: 3px 3px 0 #080e18;
    padding: 12px 15px;
    font-size: 16px;
    font-weight: bold;
    letter-spacing: 1px;
    margin-bottom: 15px;
}

/* Pixel-style cards */

.pixel-card {
    background: #29384a;
    border: 3px solid #080e18;
    box-shadow: 4px 4px 0 #080e18;
    padding: 20px;
    margin-bottom: 20px;
}

.pixel-card h3 {
    color: #ffd166;
    font-size: 17px;
    margin-top: 0;
    margin-bottom: 12px;
}

.pixel-card p {
    color: #d6dfeb;
    font-size: 14px;
    line-height: 1.6;
}

.stat-card {
    background: #263649;
    border: 3px solid #080e18;
    box-shadow: 4px 4px 0 #080e18;
    padding: 16px 10px;
    text-align: center;
    margin-bottom: 15px;
}

.stat-label {
    color: #aebdd0;
    font-size: 12px;
    letter-spacing: 1px;
}

.stat-value {
    color: #ffd166;
    font-size: 25px;
    font-weight: bold;
    margin-top: 8px;
}

/* Input fields */

div[data-testid="stNumberInput"] label {
    color: #f3e9d2 !important;
    font-family: 'Courier New', monospace;
    font-weight: bold;
}

div[data-testid="stNumberInput"] input {
    background: #172333;
    color: #ffffff;
    border: 2px solid #657991;
    border-radius: 0;
    font-family: 'Courier New', monospace;
}

/* Prediction button */

.stButton > button {
    background: #4b9b69;
    color: #ffffff;
    border: 3px solid #14251c;
    border-radius: 0;
    box-shadow: 4px 4px 0 #080e18;
    font-family: 'Courier New', monospace;
    font-weight: bold;
    letter-spacing: 1px;
    padding: 12px 20px;
    width: 100%;
    transition: 0.15s;
}

.stButton > button:hover {
    background: #64b881;
    color: #ffffff;
    border-color: #14251c;
    transform: translateY(-2px);
}

/* Progress bar */

div[data-testid="stProgress"] > div > div {
    background-color: #4b9b69;
}

div[data-testid="stProgress"] > div {
    background-color: #172333;
}

/* Result banner */

.result-banner {
    background: #1c4637;
    border: 3px solid #4b9b69;
    box-shadow: 4px 4px 0 #080e18;
    padding: 20px;
    text-align: center;
    margin-top: 15px;
}

.result-banner h2 {
    color: #a7f3b9;
    font-size: 23px;
    margin: 0 0 12px 0;
}

.result-banner .result-value {
    color: #ffffff;
    font-size: 27px;
    font-weight: bold;
}

/* Footer */

.footer {
    background: #202d40;
    border: 3px solid #080e18;
    padding: 18px;
    margin-top: 25px;
    text-align: center;
    color: #ffd166;
    font-size: 15px;
    font-weight: bold;
    letter-spacing: 1px;
}

/* Mobile responsiveness */

@media (max-width: 768px) {
    .hero {
        padding: 20px 10px;
    }

    .hero p {
        font-size: 11px;
    }

    .pixel-card {
        padding: 15px;
    }

    .stat-value {
        font-size: 20px;
    }
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>STUDENT MODE</h1>
    <p>LEVELING UP EVERY DAY</p>
    <div class="heart">♥</div>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# STUDENT STATS
# --------------------------------------------------

st.markdown("""
<div class="section-title">
    STUDENT DASHBOARD
</div>
""", unsafe_allow_html=True)

stat1, stat2, stat3, stat4 = st.columns(4)

with stat1:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-label">FOCUS</div>
        <div class="stat-value">📚</div>
    </div>
    """, unsafe_allow_html=True)

with stat2:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-label">SKILLS</div>
        <div class="stat-value">⭐</div>
    </div>
    """, unsafe_allow_html=True)

with stat3:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-label">CONFIDENCE</div>
        <div class="stat-value">💚</div>
    </div>
    """, unsafe_allow_html=True)

with stat4:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-label">EXPERIENCE</div>
        <div class="stat-value">🏆</div>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# MAIN CONTENT
# --------------------------------------------------

left, right = st.columns([1.5, 1])

# --------------------------------------------------
# LEFT PANEL: INPUT FORM
# --------------------------------------------------

with left:

    st.markdown("""
    <div class="section-title">
        🎮 STUDENT RESULT PREDICTION
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="pixel-card">
        <h3>YOUR ACADEMIC PROFILE</h3>
        <p>
            Enter your academic details below.
            Your next achievement is waiting!
        </p>
    </div>
    """, unsafe_allow_html=True)

    with st.container():

        study_hours = st.number_input(
            "📚 Study Hours Per Day",
            min_value=0.0,
            max_value=24.0,
            value=5.0,
            step=0.5
        )

        attendance = st.number_input(
            "📅 Attendance (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0,
            step=1.0
        )

        assignment_score = st.number_input(
            "📝 Assignment Score",
            min_value=0.0,
            max_value=100.0,
            value=70.0,
            step=1.0
        )

        cgpa = st.number_input(
            "⭐ Previous CGPA",
            min_value=0.0,
            max_value=10.0,
            value=7.0,
            step=0.1
        )

        predict_button = st.button(
            "🚀 PREDICT MY RESULT",
            use_container_width=True
        )

# --------------------------------------------------
# RIGHT PANEL: ACADEMIC PROGRESS
# --------------------------------------------------

with right:

    st.markdown("""
    <div class="section-title">
        📊 YOUR PROGRESS
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="pixel-card">
        <h3>TODAY'S QUEST</h3>
        <p>
            ✓ Plan your study session<br>
            ✓ Complete your assignments<br>
            ✓ Improve your attendance<br>
            ✓ Keep learning every day
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="pixel-card">
        <h3>SKILLS UNLOCKED</h3>
        <p>
            🟦 Communication<br>
            🟨 Leadership<br>
            🟩 Problem Solving<br>
            🟪 Critical Thinking
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="pixel-card">
        <h3>ACHIEVEMENTS</h3>
        <p>
            🏅 First Study Session<br>
            🏅 Assignment Completed<br>
            🏅 Attendance Milestone<br>
            🏅 Academic Growth
        </p>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# PREDICTION LOGIC
# --------------------------------------------------

if predict_button:

    input_data = pd.DataFrame([{
        "Study_Hours": study_hours,
        "Attendance": attendance,
        "Assignment_Score": assignment_score,
        "CGPA_3": cgpa
    }])

    prediction = model.predict(input_data)

    result = str(prediction[0])

    st.markdown("""
    <div class="section-title">
        🏆 PREDICTION RESULT
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="result-banner">
        <h2>🎉 PREDICTION COMPLETE!</h2>
        <div class="result-value">
            {result}
        </div>
        <p>
            Keep learning, keep growing, and keep moving forward!
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.balloons()

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    ♥ IT'S NOT A RACE. IT'S YOUR JOURNEY. ⭐
</div>
""", unsafe_allow_html=True)
