def calculate_result(scores):

    if len(scores) == 0:
        return 0

    return round(sum(scores) / len(scores), 1)


def performance_message(score):

    if score >= 9:
        return "🌟 Outstanding! You're interview ready."

    elif score >= 8:
        return "🎉 Excellent! Keep practicing."

    elif score >= 7:
        return "👍 Good performance."

    elif score >= 5:
        return "🙂 Average. Improve your concepts."

    else:
        return "📚 Keep learning and practice more."