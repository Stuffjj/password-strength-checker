
from analyzer.pattern_detector import detect_patterns


def test_repeated_characters():
    result = detect_patterns("helloooo")

    assert "Repeated characters detected." in result


def test_sequential_numbers():
    result = detect_patterns("hello123456")

    assert "Sequential numbers detected." in result


def test_keyboard_patterns():
    result = detect_patterns("mypasswordqwerty")

    assert "Common keyboard pattern detected." in result


def test_repeated_sequence():
    result = detect_patterns("abcabcabc")

    assert "Repeated sequence detected." in result


def test_empty_password():
    result = detect_patterns("")

    assert result == []


def test_normal_password():
    result = detect_patterns("BlueSky!River92")

    assert result == []
