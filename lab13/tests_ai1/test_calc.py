import pytest
import calc


@pytest.mark.parametrize("score, expected", [
    (0, "F"),
    (59.99, "F"),
    (60, "D"),
    (69.99, "D"),
    (70, "C"),
    (79.99, "C"),
    (80, "B"),
    (89.99, "B"),
    (90, "A"),
    (100, "A"),
])
def test_letter_grade(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize("scores, expected", [
    ([100], 4.0),
    ([0], 0.0),
    ([95, 85, 75, 65, 55], 2.0),
    ([90, 80], 3.5),
])
def test_gpa(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected", [
        (3.8, 15, False, 100),
        (3.4, 12, False, 70),
        (3.0, 10, False, 50),
        (2.9, 15, False, 0),
        (4.0, 20, True, 0),
    ]
)
def test_scholarship(
    gpa_val, credits, violation, expected
):
    assert calc.scholarship(
        gpa_val, credits, violation
    ) == expected


@pytest.mark.parametrize("gpa_val, credits", [
    (-0.1, 15),
    (4.1, 15),
    (3.5, -1),
])
def test_scholarship_invalid(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize("values, expected", [
    ((0, 0, 0, 0, 0), 0),
    ((10, 40, 10, 10, 30), 100),
    ((5, 20, 5, 5, 15), 50),
])
def test_total_score(values, expected):
    assert calc.total_score(*values) == expected


@pytest.mark.parametrize("values", [
    (-1, 20, 5, 5, 15),
    (11, 20, 5, 5, 15),
    (5, -1, 5, 5, 15),
    (5, 41, 5, 5, 15),
    (5, 20, 11, 5, 15),
])
def test_total_score_invalid(values):
    with pytest.raises(ValueError):
        calc.total_score(*values)


@pytest.mark.parametrize("exam", [-1, 31])
def test_total_score_invalid_exam(exam):
    with pytest.raises(ValueError):
        calc.total_score(5, 20, 5, 5, exam)
