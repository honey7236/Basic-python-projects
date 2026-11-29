import html
import random
import time
import streamlit as st
from streamlit_autorefresh import st_autorefresh
from data import python_questions, gk_questions, cs_questions

# ----------------------------- PAGE CONFIG -----------------------------
st.set_page_config(
    page_title="QuizVerse | The Ultimate Quiz Arena",
    page_icon="❓",
    layout="centered",
    initial_sidebar_state="collapsed",
)

QUESTIONS_PER_QUIZ = 10
QUESTION_TIME_LIMIT = 15
DEFAULT_EXPLANATION = "No explanation available for this question."

CATEGORIES = {
    "🐍 Python": python_questions,
    "🌍 General Knowledge": gk_questions,
    "💻 Computer Science": cs_questions,
}

# ----------------------------- STYLES -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Poppins:wght@300;400;500;600&display=swap');

html, body, [class*="css"] { font-family: 'Poppins', sans-serif; }

.stApp {
    background: radial-gradient(circle at 20% 20%, #1b1035 0%, #0a0518 45%, #05030d 100%);
    color: #eae6ff;
}
#MainMenu, footer, header {visibility: hidden;}

.hero { text-align: center; padding: 1.4rem 1rem 1rem 1rem; }
.hero h1 {
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 2.6rem;
    background: linear-gradient(90deg, #7f5af0, #2cb67d, #ff8906);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.2rem;
    letter-spacing: 1px;
}
.hero p { color: #a6a1c9; font-size: 0.95rem; margin-top: 0; }

.glass-card {
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 20px;
    padding: 1.8rem 1.6rem;
    backdrop-filter: blur(14px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.45);
    margin-bottom: 1.2rem;
}

.stat-box {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 16px;
    padding: 0.9rem 0.6rem;
    text-align: center;
}
.stat-box .label { font-size: 0.72rem; color: #a6a1c9; text-transform: uppercase; letter-spacing: 1px; }
.stat-box .value { font-family: 'Orbitron', sans-serif; font-size: 1.5rem; font-weight: 700; color: #fff; margin-top: 0.15rem; }

.progress-track {
    height: 10px;
    border-radius: 999px;
    background: rgba(255,255,255,0.08);
    overflow: hidden;
    margin-bottom: 0.8rem;
}
.progress-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #7f5af0, #2cb67d);
    transition: width 0.4s ease;
}

.timer-banner {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.75rem 1.1rem;
    border-radius: 14px;
    background: rgba(127, 90, 240, 0.16);
    border: 1px solid rgba(127, 90, 240, 0.4);
    margin: 0.9rem 0 0.4rem 0;
    font-weight: 600;
}
.timer-warning {
    background: rgba(255, 137, 6, 0.18);
    border: 1px solid rgba(255, 137, 6, 0.55);
    color: #ffd18c;
}
.timer-value {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.15rem;
    font-weight: 700;
}
.timer-track {
    height: 6px;
    border-radius: 999px;
    background: rgba(255,255,255,0.08);
    overflow: hidden;
    margin-bottom: 0.9rem;
}
.timer-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #2cb67d, #7f5af0);
    transition: width 0.3s linear;
}
.timer-fill-warning {
    background: linear-gradient(90deg, #ff5858, #ff8906);
}

.category-badge {
    display: inline-block;
    padding: 0.4rem 1.1rem;
    border-radius: 999px;
    background: linear-gradient(90deg, rgba(127,90,240,0.25), rgba(44,182,125,0.25));
    border: 1px solid rgba(255,255,255,0.15);
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 0.5px;
    color: #fff;
    margin-bottom: 0.8rem;
}

.question-text {
    font-size: 1.25rem;
    font-weight: 600;
    color: #fff;
    margin: 0.6rem 0 1.2rem 0;
    line-height: 1.5;
}

.feedback {
    text-align: center;
    font-size: 1.05rem;
    font-weight: 600;
    padding: 0.85rem 1rem;
    border-radius: 14px;
    margin: 0.8rem 0 0.6rem 0;
    animation: pop 0.25s ease-out;
}
@keyframes pop {
    0% { transform: scale(0.95); opacity: 0; }
    100% { transform: scale(1); opacity: 1; }
}
.fb-correct { background: rgba(44, 182, 125, 0.18); border: 1px solid rgba(44,182,125,0.45); color: #7bf0bd; }
.fb-wrong   { background: rgba(255, 88, 88, 0.15); border: 1px solid rgba(255,88,88,0.4); color: #ff9d9d; }
.fb-timeout { background: rgba(255, 137, 6, 0.18); border: 1px solid rgba(255, 137, 6, 0.5); color: #ffd18c; }

.explanation-box {
    background: rgba(255, 255, 255, 0.05);
    border-left: 4px solid #7f5af0;
    border-radius: 10px;
    padding: 0.85rem 1rem;
    margin: 0.5rem 0 1rem 0;
    color: #dcd6ff;
    font-size: 0.94rem;
    line-height: 1.5;
}

.result-score {
    text-align: center;
    font-family: 'Orbitron', sans-serif;
    font-size: 3rem;
    font-weight: 900;
    background: linear-gradient(90deg, #7f5af0, #2cb67d, #ff8906);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0.6rem 0;
}

.result-grade {
    text-align: center;
    font-size: 1.1rem;
    color: #a6a1c9;
    margin-bottom: 0.6rem;
}

.perf-message {
    text-align: center;
    font-size: 1rem;
    font-weight: 600;
    color: #7bf0bd;
    background: rgba(44, 182, 125, 0.12);
    border: 1px solid rgba(44, 182, 125, 0.35);
    border-radius: 12px;
    padding: 0.65rem 1rem;
    margin: 0.6rem 0 1.1rem 0;
}

.section-title {
    font-size: 1.15rem;
    font-weight: 600;
    color: #ffffff;
    margin: 1.2rem 0 0.7rem 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.12);
    padding-bottom: 0.35rem;
}

.stButton>button {
    width: 100%;
    border-radius: 12px;
    background: linear-gradient(90deg, #7f5af0, #5c3fd6);
    color: white;
    border: none;
    padding: 0.65rem 1.4rem;
    font-weight: 600;
    font-size: 1rem;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
    margin-bottom: 0.5rem;
}
.stButton>button:hover { transform: translateY(-2px); box-shadow: 0 6px 18px rgba(127,90,240,0.4); }

.stTextInput input {
    border-radius: 12px !important;
    background: rgba(255,255,255,0.07) !important;
    color: #fff !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
}

.stRadio > label { display: none; }
.stRadio [role="radiogroup"] > label {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: 12px;
    padding: 0.7rem 1rem;
    margin-bottom: 0.5rem;
    width: 100%;
    transition: background 0.15s ease, border 0.15s ease;
}
.stRadio [role="radiogroup"] > label:hover {
    background: rgba(127,90,240,0.15);
    border: 1px solid rgba(127,90,240,0.4);
}
</style>
""", unsafe_allow_html=True)

# ----------------------------- SESSION STATE -----------------------------
SESSION_DEFAULTS = {
    "screen": "welcome",
    "name": "",
    "category_name": "",
    "quiz_questions": [],
    "q_index": 0,
    "correct_score": 0,
    "wrong_score": 0,
    "timeout_score": 0,
    "feedback": None,
    "answered": False,
    "question_start_time": None,
    "answer_history": [],
}


def init_session_state():
    """Ensure all required session-state variables exist."""
    for key, default_value in SESSION_DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = list(default_value) if isinstance(default_value, list) else default_value


init_session_state()


def start_quiz(name, category_name):
    """Initialize a fresh quiz session for the chosen player and category."""
    pool = CATEGORIES[category_name]
    st.session_state.name = name
    st.session_state.category_name = category_name
    st.session_state.quiz_questions = random.sample(pool, QUESTIONS_PER_QUIZ)
    st.session_state.q_index = 0
    st.session_state.correct_score = 0
    st.session_state.wrong_score = 0
    st.session_state.timeout_score = 0
    st.session_state.feedback = None
    st.session_state.answered = False
    st.session_state.answer_history = []
    st.session_state.question_start_time = time.time()
    st.session_state.screen = "quiz"


def restart():
    """Clear all quiz state and widget keys so the user can start fresh."""
    keys_to_clear = list(SESSION_DEFAULTS.keys()) + [
        k for k in st.session_state.keys() if k.startswith(("opt_", "timer_refresh_"))
    ]
    for key in keys_to_clear:
        if key in st.session_state:
            del st.session_state[key]
    init_session_state()


def record_answer(question_data, selected_answer, timed_out=False):
    """Evaluate a submission or timeout once and append it to answer_history."""
    # Guard against duplicate submissions or double-counting on timer reruns.
    if st.session_state.answered or len(st.session_state.answer_history) > st.session_state.q_index:
        return

    correct_answer = question_data["answer"]
    explanation = question_data.get("explanation", DEFAULT_EXPLANATION)

    if timed_out:
        st.session_state.feedback = "timeout"
        st.session_state.wrong_score += 1
        st.session_state.timeout_score += 1
        is_correct = False
        recorded_selection = "Timed Out (No Answer)"
    elif selected_answer == correct_answer:
        st.session_state.feedback = "correct"
        st.session_state.correct_score += 1
        is_correct = True
        recorded_selection = selected_answer
    else:
        st.session_state.feedback = "wrong"
        st.session_state.wrong_score += 1
        is_correct = False
        recorded_selection = selected_answer

    st.session_state.answered = True
    st.session_state.answer_history.append({
        "q_number": st.session_state.q_index + 1,
        "question": question_data["question"],
        "selected": recorded_selection,
        "correct_answer": correct_answer,
        "is_correct": is_correct,
        "timed_out": timed_out,
        "explanation": explanation,
    })


def get_performance_grade(percentage):
    """Return the existing grade label based on percentage score."""
    if percentage >= 80:
        return "🏆 Quiz Master!"
    if percentage >= 60:
        return "🥈 Great Effort!"
    if percentage >= 40:
        return "🥉 Not Bad, Keep Practicing!"
    return "📘 Time to Review the Basics!"


def get_performance_message(percentage):
    """Return the accuracy-based encouragement message for the dashboard."""
    if percentage >= 90:
        return "Excellent performance!"
    if percentage >= 75:
        return "Very good! Keep practising."
    if percentage >= 50:
        return "Good effort. Continue improving."
    return "Keep practising. You can improve!"


# ----------------------------- HERO -----------------------------
st.markdown("""
<div class="hero">
    <h1>❓ QUIZVERSE</h1>
    <p>Test your knowledge across the arena. Speed and accuracy win the crown.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)

# ----------------------------- WELCOME SCREEN -----------------------------
if st.session_state.screen == "welcome":
    st.subheader("Enter the Arena")
    name_input = st.text_input("What should we call you?", placeholder="Your name")

    st.markdown("#### Choose your battlefield")
    category_choice = st.radio(
        "Category",
        list(CATEGORIES.keys()),
        label_visibility="collapsed",
    )

    st.caption(f"⏱️ Each quiz has {QUESTIONS_PER_QUIZ} questions with a {QUESTION_TIME_LIMIT}-second timer per question.")

    if st.button("⚔️ Start Quiz"):
        if not name_input.strip():
            st.warning("Please enter your name to begin.")
        else:
            start_quiz(name_input.strip(), category_choice)
            st.rerun()

# ----------------------------- QUIZ SCREEN -----------------------------
elif st.session_state.screen == "quiz":
    idx = st.session_state.q_index
    total = len(st.session_state.quiz_questions)
    q = st.session_state.quiz_questions[idx]

    progress_pct = int((idx / total) * 100)
    st.markdown(f"""
    <div class="progress-track"><div class="progress-fill" style="width:{progress_pct}%;"></div></div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"<div class='stat-box'><div class='label'>Question</div>"
                    f"<div class='value'>{idx+1}/{total}</div></div>", unsafe_allow_html=True)
    with col2:
        st.markdown(f"<div class='stat-box'><div class='label'>Correct</div>"
                    f"<div class='value'>{st.session_state.correct_score}</div></div>", unsafe_allow_html=True)
    with col3:
        st.markdown(f"<div class='stat-box'><div class='label'>Wrong</div>"
                    f"<div class='value'>{st.session_state.wrong_score}</div></div>", unsafe_allow_html=True)

    # Live 15-second countdown timer while waiting for the user's answer.
    if not st.session_state.answered:
        if st.session_state.question_start_time is None:
            st.session_state.question_start_time = time.time()

        elapsed = int(time.time() - st.session_state.question_start_time)
        remaining = max(0, QUESTION_TIME_LIMIT - elapsed)

        if remaining <= 0:
            record_answer(q, None, timed_out=True)
            st.rerun()

        # Refresh every 1000 ms only while the question is active.
        st_autorefresh(interval=1000, key=f"timer_refresh_{idx}")

        timer_pct = int((remaining / QUESTION_TIME_LIMIT) * 100)
        is_low = remaining <= 5
        banner_cls = "timer-banner timer-warning" if is_low else "timer-banner"
        fill_cls = "timer-fill timer-fill-warning" if is_low else "timer-fill"
        st.markdown(f"""
        <div class="{banner_cls}">
            <span>⏱️ Time Remaining</span>
            <span class="timer-value">{remaining}s</span>
        </div>
        <div class="timer-track"><div class="{fill_cls}" style="width:{timer_pct}%;"></div></div>
        """, unsafe_allow_html=True)
    else:
        st.write("")

    st.markdown(f"<span class='category-badge'>{html.escape(st.session_state.category_name)}</span>", unsafe_allow_html=True)
    st.markdown(f"<div class='question-text'>Q{idx+1}. {html.escape(q['question'])}</div>", unsafe_allow_html=True)

    if not st.session_state.answered:
        selected = st.radio("Options", q["options"], label_visibility="collapsed", key=f"opt_{idx}")

        if st.button("✅ Submit Answer"):
            record_answer(q, selected, timed_out=False)
            st.rerun()
    else:
        safe_answer = html.escape(q["answer"])
        safe_explanation = html.escape(q.get("explanation", DEFAULT_EXPLANATION))

        if st.session_state.feedback == "correct":
            st.markdown("<div class='feedback fb-correct'>✅ Correct answer!</div>", unsafe_allow_html=True)
        elif st.session_state.feedback == "timeout":
            st.markdown(
                f"<div class='feedback fb-timeout'>⏰ Time's up! Question marked as unanswered (incorrect). "
                f"The correct answer is <b>{safe_answer}</b></div>",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"<div class='feedback fb-wrong'>❌ Wrong! The correct answer is <b>{safe_answer}</b></div>",
                unsafe_allow_html=True,
            )

        st.markdown(
            f"<div class='explanation-box'>💡 <b>Explanation:</b> {safe_explanation}</div>",
            unsafe_allow_html=True,
        )

        next_label = "➡️ Next Question" if idx + 1 < total else "🏁 Finish Quiz"
        if st.button(next_label):
            st.session_state.q_index += 1
            st.session_state.answered = False
            st.session_state.feedback = None
            if st.session_state.q_index >= total:
                st.session_state.question_start_time = None
                st.session_state.screen = "result"
            else:
                st.session_state.question_start_time = time.time()
            st.rerun()

# ----------------------------- RESULT SCREEN -----------------------------
elif st.session_state.screen == "result":
    total = len(st.session_state.quiz_questions)
    correct = st.session_state.correct_score
    wrong = st.session_state.wrong_score
    timed_out = st.session_state.timeout_score
    percentage = round((correct / total) * 100, 1) if total > 0 else 0.0

    grade = get_performance_grade(percentage)
    perf_message = get_performance_message(percentage)

    st.balloons()
    st.markdown(
        f"<h3 style='text-align:center;'>Well played, {html.escape(st.session_state.name)}!</h3>",
        unsafe_allow_html=True,
    )
    st.markdown(f"<div class='result-score'>{percentage}%</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='result-grade'>{grade}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='perf-message'>{perf_message}</div>", unsafe_allow_html=True)

    # Performance Analysis Dashboard
    st.markdown("<div class='section-title'>📊 Performance Analysis Dashboard</div>", unsafe_allow_html=True)
    info_col1, info_col2 = st.columns(2)
    with info_col1:
        st.markdown(f"**Student Name:** {st.session_state.name}")
        st.markdown(f"**Category:** {st.session_state.category_name}")
    with info_col2:
        st.markdown(f"**Accuracy:** {percentage}%")
        st.markdown(f"**Performance Grade:** {grade}")

    st.progress(min(max(int(round(percentage)), 0), 100))

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Questions", total)
    m2.metric("Correct Answers", correct)
    m3.metric("Incorrect Answers", wrong)
    m4.metric("Timed-Out Questions", timed_out)

    # Incorrect Answer Review
    st.markdown("<div class='section-title'>📝 Incorrect Answer Review</div>", unsafe_allow_html=True)
    incorrect_items = [item for item in st.session_state.answer_history if not item["is_correct"]]

    if not incorrect_items:
        st.success("Excellent! You answered every question correctly.")
    else:
        for i, item in enumerate(incorrect_items, start=1):
            status_tag = "⏰ Timed Out" if item["timed_out"] else "❌ Incorrect"
            q_num = item.get("q_number", i)
            with st.expander(f"{status_tag} — Q{q_num}: {item['question']}"):
                st.markdown(f"**1. Question:** {item['question']}")
                st.markdown(f"**2. Your Selected Answer:** `{item['selected']}`")
                st.markdown(f"**3. Correct Answer:** `{item['correct_answer']}`")
                st.info(f"**4. Explanation:** {item['explanation']}")

    st.write("")
    if st.button("🔁 Play Again"):
        restart()
        st.rerun()

st.markdown('</div>', unsafe_allow_html=True)

st.markdown(
    "<p style='text-align:center; color:#605b82; font-size:0.78rem;'>"
    "Built with Streamlit • QuizVerse Enhanced</p>",
    unsafe_allow_html=True,
)
