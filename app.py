import streamlit as st
from agents import orchestrator, load_memory

st.title("Autonomous Education Coach - Local LLM Prototype")

goal = st.text_input("Enter your study goal:")
score = st.number_input("Enter previous test score:", 0, 100)

if st.button("Run Learning Cycle"):
    result = orchestrator(goal, score)
    st.subheader("Adaptive Study Plan")
    st.write(result)

if st.button("Show Learner Memory"):
    memory = load_memory()
    st.json(memory)