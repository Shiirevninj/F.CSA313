import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize("email, expected", [
    ("user@example.com", True),
    ("a@b.co", True),
    ("user.name@example.org", True),
    ("user@mail.example.com", True),
    ("userexample.com", False),
    ("user@@example.com", False),
    ("user@example", False),
    ("@example.com", False),
    ("user@test.com", False),
    ("user@", False),
    ("", False),
    ("a@.com", True),
    ("A@TEST.COM", False),
])
def test_is_valid_email(email, expected):
    assert is_valid_email(email) == expected


@pytest.mark.parametrize("pw, expected", [
    ("", "weak"),
    ("abc1234", "weak"),
    ("1234567", "weak"),
    ("abcdefgh", "medium"),
    ("12345678", "medium"),
    ("!!!!!!!!", "medium"),
    ("abcdefg1", "strong"),
    ("a1234567", "strong"),
    ("abc12345", "strong"),
    ("abcdefghijk1", "strong"),
    ("abc!@#$%", "medium"),
    ("1234!@#$", "medium"),
])
def test_password_strength(pw, expected):
    assert password_strength(pw) == expected
