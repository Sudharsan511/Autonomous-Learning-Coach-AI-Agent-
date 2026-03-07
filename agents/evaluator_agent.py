import requests

def evaluate_answers(questions, answers):

    prompt = f"""
You are an AI evaluator.

Questions:
{questions}

Student Answers:
{answers}

Evaluate answers and give a score out of 100.
Explain mistakes briefly.
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model":"mistral",
            "prompt":prompt,
            "stream":False
        }
    )

    return response.json()["response"]