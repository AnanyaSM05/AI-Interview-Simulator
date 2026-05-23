from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import streamlit as st
import requests
import re
import plotly.express as px
from streamlit_option_menu import option_menu

# ================= PAGE CONFIG =================
st.set_page_config(page_title="AI Interview Simulator", layout="wide")

# ================= CUSTOM CSS =================
st.markdown("""
<style>

/* ===== MAIN APP ===== */
.stApp {
    background: linear-gradient(135deg,#050816,#0f172a,#111827);
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: white;
}

/* Overlay */
.stApp::before {
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(5,5,20,0.45);
    z-index: -1;
}

/* Hide Branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* ===== TITLE ===== */
.main-title {
    text-align: center;
    font-size: 58px;
    font-weight: 800;
    margin-top: -20px;
    margin-bottom: 25px;

    background: linear-gradient(
        90deg,
        #c084fc,
        #e879f9,
        #60a5fa
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;

    text-shadow: 0px 0px 30px rgba(192,132,252,0.5);
}

/* ===== SIDEBAR ===== */
section[data-testid="stSidebar"] {
    background: rgba(10,10,25,0.8);
    backdrop-filter: blur(15px);
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* ===== BUTTON ===== */
.stButton > button {
    background: linear-gradient(
        90deg,
        #9333ea,
        #ec4899,
        #3b82f6
    );

    color: white;
    border: none;
    border-radius: 14px;
    height: 52px;
    font-size: 17px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    transform: scale(1.04);
    box-shadow: 0px 0px 25px rgba(192,132,252,0.7);
}

/* ===== INPUTS ===== */
.stTextInput input,
.stTextArea textarea {
    background: rgba(255,255,255,0.05) !important;
    color: white !important;
    border-radius: 15px !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    padding: 12px !important;
}

/* ===== SELECT BOX ===== */
div[data-baseweb="select"] {
    background: rgba(255,255,255,0.05) !important;
    border-radius: 15px !important;
}

/* ===== METRIC ===== */
div[data-testid="metric-container"] {
    background: rgba(255,255,255,0.05);
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.08);
    padding: 20px;
    box-shadow: 0px 0px 20px rgba(0,0,0,0.35);
}

</style>
""", unsafe_allow_html=True)

# ================= TITLE =================
st.markdown(
    """
    <h1 class='main-title'>
        🤖 AI Interview Simulator
    </h1>
    """,
    unsafe_allow_html=True
)

# ================= LOGIN =================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    col1, col2, col3 = st.columns([1.5,1,1.5])

    with col2:

        st.markdown("## 🔐 Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            if username == "admin" and password == "admin123":

                st.session_state.logged_in = True
                st.rerun()

            else:
                st.error("❌ Invalid Username or Password")

    st.stop()

# ================= LOGOUT =================
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

# ================= SESSION =================
if "scores" not in st.session_state:
    st.session_state.scores = []

if "question" not in st.session_state:
    st.session_state.question = ""

# ================= SIDEBAR =================
with st.sidebar:

    selected = option_menu(
        menu_title="Main Menu",
        options=[
            "Interview",
            "Dashboard",
            "Coding Practice",
            "Reports"
        ],
        icons=[
            "robot",
            "bar-chart",
            "code-slash",
            "file-earmark-text"
        ],
        menu_icon="menu-button",
        default_index=0
    )

# ================= API =================
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# PUT YOUR API KEY HERE
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# ================= INTERVIEW =================
if selected == "Interview":

    st.header("🎤 AI Interview Section")

    role = st.selectbox(
        "💼 Select Job Role",
        ["Python Developer", "Data Analyst", "AIML Engineer"]
    )

    difficulty = st.selectbox(
        "📈 Select Difficulty",
        ["Beginner", "Intermediate", "Advanced"]
    )

    interview_type = st.selectbox(
        "🗂️ Interview Type",
        ["Technical", "HR", "Behavioral", "Coding"]
    )

    company = st.selectbox(
        "🏢 Select Company",
        ["Google", "Amazon", "Microsoft", "TCS", "Infosys"]
    )

    # ================= GENERATE QUESTION =================
    if st.button("🎯 Generate Interview Question"):

        if interview_type == "Coding":

            prompt = f"""
            Ask one coding interview question for a
            {role} candidate applying to {company}.

            Difficulty: {difficulty}

            Only give question.
            No solution.
            """

        else:

            prompt = f"""
            Ask one {difficulty} level {interview_type}
            interview question for a {role}
            candidate applying to {company}.
            """

        data = {
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        try:

            response = requests.post(
                API_URL,
                headers=headers,
                json=data
            )

            result = response.json()
            

            # DEBUG
            # st.write(result)

            if "choices" in result:

                question = result["choices"][0]["message"]["content"]

                st.session_state.question = question

                st.subheader("📝 Interview Question")
                st.success(question)

            else:

                st.error("❌ API Error")
                st.write(result)

        except Exception as e:
            st.error(f"Error: {e}")

    # Show Previous Question
    if st.session_state.question != "":
        st.subheader("📝 Current Interview Question")
        st.info(st.session_state.question)

    # ================= ANSWER BOX =================
    user_answer = st.text_area("✍️ Enter your answer")

    # ================= EVALUATE =================
    if st.button("✅ Evaluate Answer"):

        if user_answer == "":
            st.warning("Please enter your answer first.")

        else:

            eval_prompt = f"""
            Evaluate this interview answer.

            Role:
            {role}

            Company:
            {company}

            Difficulty:
            {difficulty}

            Interview Type:
            {interview_type}

            Question:
            {st.session_state.question}

            Candidate Answer:
            {user_answer}

            Give:
            1. Score out of 10
            2. Strengths
            3. Weaknesses
            4. Improvements
            """

            data = {
                "model": "meta-llama/llama-3-8b-instruct",
                "messages": [
                    {"role": "user", "content": eval_prompt}
                ]
            }

            try:

                response = requests.post(
                    API_URL,
                    headers=headers,
                    json=data
                )

                result = response.json()

                if "choices" in result:

                    evaluation = result["choices"][0]["message"]["content"]

                    st.subheader("📋 Evaluation Report")
                    st.write(evaluation)

                    # Extract Score
                    numbers = re.findall(r'\d+', evaluation)

                    if numbers:

                        score = int(numbers[0])

                        if score <= 10:

                            st.session_state.scores.append(score)

                            if score >= 8:
                                st.success("🔥 Strong Candidate")
                                st.balloons()

                            elif score >= 5:
                                st.warning("⚡ Intermediate Candidate")

                            else:
                                st.error("📚 Needs Improvement")

                    # Tips
                    st.info("""
                    💡 Interview Tips:
                    - Explain your logic clearly
                    - Stay confident
                    - Mention edge cases
                    - Communicate your thought process
                    """)

                    # Download
                    st.download_button(
                        label="📥 Download Report",
                        data=evaluation,
                        file_name="Interview_Report.txt",
                        mime="text/plain"
                    )

                else:

                    st.error("❌ API Error")
                    st.write(result)

            except Exception as e:
                st.error(f"Error: {e}")

# ================= DASHBOARD =================
if selected == "Dashboard":

    st.header("📊 Performance Dashboard")

    if st.session_state.scores:

        avg_score = sum(st.session_state.scores) / len(st.session_state.scores)

        st.metric("⭐ Average Score", f"{avg_score:.1f}/10")
        st.metric("🧪 Interviews Taken", len(st.session_state.scores))

        chart_data = {
            "Interview": list(range(1, len(st.session_state.scores) + 1)),
            "Score": st.session_state.scores
        }

        fig = px.line(
            chart_data,
            x="Interview",
            y="Score",
            title="📈 Performance Trend",
            markers=True
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No interview data available yet.")

# ================= CODING PRACTICE =================
if selected == "Coding Practice":

    st.header("💻 Coding Practice")

    st.subheader("Sample Coding Question")

    st.code(
        '''
def sum_array(arr):
    return sum(arr)
        ''',
        language='python'
    )

    st.write("Practice coding questions here.")

# ================= REPORTS =================
if selected == "Reports":

    st.header("📄 Reports")

    st.write("Download and review your interview evaluations.")