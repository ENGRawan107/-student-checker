def is_valid_score(score):
    return score >= 0 and score <= 100


def classify_score(score):
    if score >= 85:
        return "Excellent"
    elif score >= 50:
        return "Passed"
    else:
        return "Failed"
    
def get_advice(score):
    if score >= 85:
        return "Try advanced exercises."
    elif score >= 70:
        return "Review small mistakes and practice more."
    elif score >= 50:
        return "You passed, but you need more practice."
    else:
        return "You need support and should review the basics."