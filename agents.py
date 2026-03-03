import requests
import json

# ---------------- MEMORY ----------------

def load_memory():
    try:
        with open("memory.json", "r") as f:
            return json.load(f)
    except:
        return {"history": []}

def save_memory(memory):
    with open("memory.json", "w") as f:
        json.dump(memory, f, indent=4)

# ---------------- STRATEGY DECISION ----------------

def decide_strategy(score):
    if score < 50:
        return "Concept Rebuild Mode"
    elif score < 75:
        return "Guided Practice Mode"
    else:
        return "Advanced Challenge Mode"

# ---------------- LOCAL LLM CALL ----------------

def call_local_llm(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]

# ---------------- PLANNER AGENT ----------------

def planner_agent(goal, strategy):
    print("[Planner Agent] Strategy:", strategy)

    prompt = f"""
You are a Study Planner Agent.

Student Goal: {goal}
Teaching Strategy: {strategy}

Generate a structured 3-day study plan.
Also briefly explain why this strategy was selected.
"""

    return call_local_llm(prompt)

# ---------------- ORCHESTRATOR ----------------

def orchestrator(goal, score):
    print("[Orchestrator] Received Score:", score)

    memory = load_memory()

    strategy = decide_strategy(score)
    print("[Orchestrator] Strategy Selected:", strategy)

    plan = planner_agent(goal, strategy)

    memory["history"].append({
        "goal": goal,
        "score": score,
        "strategy": strategy
    })

    save_memory(memory)

    print("[Orchestrator] Memory Updated")

    return plan