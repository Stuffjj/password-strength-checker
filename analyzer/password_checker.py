
from zxcvbn import zxcvbn


def check_password(password):
    """
    Analyze password strength using zxcvbn.
    """

    if not isinstance(password, str) or not password:
        return {
            "score": 0,
            "strength": "Not analyzed",
            "feedback": ["Please enter a password."]
        }

    result = zxcvbn(password)

    score = result["score"]

    strength_levels = {
        0: "Very Weak",
        1: "Weak",
        2: "Fair",
        3: "Strong",
        4: "Very Strong"
    }

    feedback = []

    warning = result["feedback"].get("warning")
    suggestions = result["feedback"].get("suggestions", [])

    if warning:
        feedback.append(warning)

    feedback.extend(suggestions)

    if not feedback:
        feedback.append("Good password. No major weaknesses detected.")

    return {
        "score": score,
        "strength": strength_levels[score],
        "feedback": feedback,
        "guesses": result["guesses"]
    }
