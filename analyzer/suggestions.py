
def generate_suggestions(password, patterns=None):
    suggestions = []

    if patterns is None:
        patterns = []

    if len(password) < 12:
        suggestions.append("Use at least 12 characters.")

    if not any(char.isupper() for char in password):
        suggestions.append("Include uppercase letters.")

    if not any(char.islower() for char in password):
        suggestions.append("Include lowercase letters.")

    if not any(char.isdigit() for char in password):
        suggestions.append("Include numbers.")

    if not any(not char.isalnum() for char in password):
        suggestions.append("Include special characters.")

    if patterns:
        suggestions.append(
            "Avoid repeated characters, sequences, and keyboard patterns."
        )

    if not suggestions:
        suggestions.append(
            "Your password meets these basic security checks."
        )

    return suggestions