
import pytest

from analyzer.password_checker import check_password


def test_empty_password():
    result = check_password("")

    assert result["strength"] == "Not analyzed"
    assert result["score"] == 0
    assert "Please enter a password." in result["feedback"]


def test_password_returns_valid_score():
    result = check_password("ExamplePassword123!")

    assert 0 <= result["score"] <= 4


def test_password_returns_strength():
    result = check_password("ExamplePassword123!")

    valid_strengths = [
        "Very Weak",
        "Weak",
        "Fair",
        "Strong",
        "Very Strong"
    ]

    assert result["strength"] in valid_strengths


def test_password_returns_feedback():
    result = check_password("ExamplePassword123!")

    assert isinstance(result["feedback"], list)
    assert len(result["feedback"]) > 0


def test_very_common_password_is_weak():
    result = check_password("password123")

    assert result["score"] <= 1
    assert result["strength"] in ["Very Weak", "Weak"]
