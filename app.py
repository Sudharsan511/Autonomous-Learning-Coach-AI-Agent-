import streamlit as st
from agents.orchestrator import run_learning_cycle
from agents.evaluator_agent import evaluate_answers
from utils.memory import load_memory
import matplotlib.pyplot as plt

st.title("Autonomous Education Coach")

# Initialize session state
if "quiz" not in st.session_state:
    st.session_state.quiz = None
if "plan" not in st.session_state:
    st.session_state.plan = None
if "level" not in st.session_state:
    st.session_state.level = None

goal = st.text_input("Enter your study goal")
score = st.number_input("Enter your previous score",0,100)

if st.button("Run Learning Cycle"):

    level, plan, quiz = run_learning_cycle(goal,score)

    st.session_state.level = level
    st.session_state.plan = plan
    st.session_state.quiz = quiz


# Display stored results
if st.session_state.level:

    st.subheader("Detected Learning Level")
    st.write(st.session_state.level)

if st.session_state.plan:

    st.subheader("Study Plan")
    st.write(st.session_state.plan)

if st.session_state.quiz:

    st.subheader("Quiz Questions")
    st.write(st.session_state.quiz)

    answers = st.text_area("Your Answers")

    if st.button("Submit Answers"):

        result = evaluate_answers(st.session_state.quiz, answers)

        st.subheader("Evaluation Result")
        st.write(result)


if st.button("Show Progress Dashboard"):

    memory = load_memory()

    scores=[item["score"] for item in memory["history"]]

    if len(scores)>0:

        fig, ax = plt.subplots()

        ax.plot(scores,marker='o')

        ax.set_title("Learning Progress")
        ax.set_xlabel("Learning Cycle")
        ax.set_ylabel("Score")

        st.pyplot(fig)


if st.button("Show Learning History"):

    memory=load_memory()

    st.json(memory)