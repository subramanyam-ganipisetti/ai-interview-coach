def evaluate_answer(answer):

    answer = answer.strip()

    # Empty answer
    if answer == "":
        return 0, "❌ You haven't entered an answer."

    # Very short answer
    elif len(answer) < 20:
        return 3, "⚠️ Answer is too short. Try explaining in more detail."

    # Good answer
    elif len(answer) < 60:
        return 6, "👍 Good attempt. Add more technical details."

    # Very good answer
    elif len(answer) < 120:
        return 8, "✅ Very good answer."

    # Excellent
    else:
        return 10, "🌟 Excellent explanation!"