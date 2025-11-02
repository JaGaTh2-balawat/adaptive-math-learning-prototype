import streamlit as st
import time
import matplotlib.pyplot as plt
from puzzle_generator import PuzzleGenerator
from tracker import PerformanceTracker
from adaptive_engine import AdaptiveEngine

# --- Streamlit Page Config ---
st.set_page_config(page_title="Math Adventures", page_icon="🧠", layout="centered")

# --- App Title ---
st.title("🧠 Math Adventures — AI Adaptive Math Learning")
st.markdown("### Smart learning that adjusts difficulty based on your performance!")

# --- Initialize Session States ---
if "difficulty" not in st.session_state:
    st.session_state.difficulty = "Easy"
if "correct_streak" not in st.session_state:
    st.session_state.correct_streak = 0
if "wrong_streak" not in st.session_state:
    st.session_state.wrong_streak = 0
if "tracker" not in st.session_state:
    st.session_state.tracker = PerformanceTracker()
if "question" not in st.session_state:
    st.session_state.question, st.session_state.answer = None, None
if "name" not in st.session_state:
    st.session_state.name = ""
if "auto_next" not in st.session_state:
    st.session_state.auto_next = True
if "input_key" not in st.session_state:
    st.session_state.input_key = str(time.time())  # unique key per question

# --- Initialize Core Modules ---
generator = PuzzleGenerator()
engine = AdaptiveEngine()

# --- Sidebar ---
with st.sidebar:
    st.header("👤 Learner Info")
    st.session_state.name = st.text_input("Enter your name:")
    st.toggle("Auto Next Question", key="auto_next", value=st.session_state.auto_next)
    st.info("Your progress adapts automatically. Answer carefully! 😉")

# --- Generate first question ---
if st.session_state.question is None and st.session_state.name:
    st.session_state.question, st.session_state.answer = generator.generate(st.session_state.difficulty)
    st.session_state.start_time = time.time()
    st.session_state.input_key = str(time.time())  # refresh key for input box

# --- Display Current Question ---
if st.session_state.name:
    st.subheader(f"🧩 Difficulty: {st.session_state.difficulty}")
    st.markdown(f"**Question:** `{st.session_state.question}`")

    user_input = st.text_input("Your Answer:", key=st.session_state.input_key)
    submit = st.button("✅ Submit Answer")

    if submit:
        # Parse user input safely
        try:
            user_answer = float(user_input)
        except (ValueError, TypeError):
            user_answer = None

        end_time = time.time()
        response_time = end_time - st.session_state.start_time

        # Float tolerance check
        correct_value = float(st.session_state.answer)
        is_correct = user_answer is not None and abs(user_answer - correct_value) < 0.01

        # Record performance
        st.session_state.tracker.record(
            st.session_state.question, is_correct, response_time, st.session_state.difficulty
        )

        # Feedback
        if is_correct:
            st.success("✅ Correct! Well done!")
            st.session_state.correct_streak += 1
            st.session_state.wrong_streak = 0
        else:
            st.error(f"❌ Wrong! Correct answer was `{st.session_state.answer}`")
            st.session_state.wrong_streak += 1
            st.session_state.correct_streak = 0

        # Adaptive difficulty update
        st.session_state.difficulty = engine.next_level(
            st.session_state.difficulty,
            st.session_state.correct_streak,
            st.session_state.wrong_streak,
        )

        # Auto-next question logic
        if st.session_state.auto_next:
            with st.spinner("🔄 Loading next question..."):
                time.sleep(1.0)
            st.session_state.question, st.session_state.answer = generator.generate(st.session_state.difficulty)
            st.session_state.start_time = time.time()
            st.session_state.input_key = str(time.time())  # new key resets input box
            st.rerun()
        else:
            st.session_state.question = None
            st.info("Click 'Start / Next Question' to continue.")

# --- Summary Section ---
if st.button("📊 Show My Progress"):
    summary = st.session_state.tracker.summary()
    st.markdown("## 📈 Session Summary")
    st.write(f"**Name:** {st.session_state.name}")
    st.write(f"**Total Questions:** {summary['total']}")
    st.write(f"**Correct Answers:** {summary['correct']}")
    st.write(f"**Accuracy:** {summary['accuracy']}%")
    st.write(f"**Average Time:** {summary['avg_time']} sec")
    st.write(f"**Next Recommended Level:** {st.session_state.difficulty}")

    # Progress Bar
    progress = summary['accuracy'] / 100
    st.progress(progress)

    # Motivational Feedback
    if summary['accuracy'] >= 80:
        st.balloons()
        st.success("🌟 Excellent! You're mastering this level!")
    elif summary['accuracy'] >= 50:
        st.info("👍 Good progress! Keep practicing.")
    else:
        st.warning("💪 Don’t worry! Try some easier puzzles to warm up.")

    # Performance Chart
    records = st.session_state.tracker.records
    if records:
        correctness = [1 if r["correct"] else 0 for r in records]
        fig, ax = plt.subplots()
        ax.plot(range(1, len(correctness) + 1), correctness, marker='o', color='blue')
        ax.set_xlabel("Question #")
        ax.set_ylabel("Correct (1) / Wrong (0)")
        ax.set_title("Performance Trend")
        st.pyplot(fig)

    st.markdown("---")
    st.caption("🎓 Adaptive learning powered by rule-based AI — built with Python & Streamlit.")
