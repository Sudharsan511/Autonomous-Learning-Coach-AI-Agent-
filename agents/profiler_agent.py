def analyze_performance(score):

    if score < 50:
        level = "Beginner"
    elif score < 75:
        level = "Intermediate"
    else:
        level = "Advanced"

    return level