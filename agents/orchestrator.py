from agents.profiler_agent import analyze_performance
from agents.planner_agent import generate_plan
from agents.assessment_agent import generate_quiz
from utils.memory import load_memory, save_memory
from utils.topic_tracker import update_topics

def run_learning_cycle(goal, score):

    memory = load_memory()

    level = analyze_performance(score)

    plan = generate_plan(goal, level)

    quiz = generate_quiz(goal)

    update_topics(goal)

    memory["history"].append({
        "goal":goal,
        "score":score,
        "level":level
    })

    save_memory(memory)

    return level, plan, quiz