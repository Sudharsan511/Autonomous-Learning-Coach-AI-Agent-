import requests

def call_llm(prompt):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]


def generate_plan(goal, level):

    prompt = f"""
You are an AI Study Planner.

Student Goal: {goal}
Student Level: {level}

Generate a structured 3-day study plan appropriate for this level.
"""

    return call_llm(prompt)