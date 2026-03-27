def generate_feedback(skills):

    suggestions = []

    if "docker" not in skills:
        suggestions.append("Add Docker experience")

    if "aws" not in skills:
        suggestions.append("Mention cloud technologies")

    suggestions.append("Include measurable achievements")

    return suggestions