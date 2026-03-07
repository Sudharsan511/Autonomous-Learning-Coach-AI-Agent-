import requests

def generate_quiz(topic):

    prompt = f"""
Generate 3 quiz questions for the topic: {topic}.
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]