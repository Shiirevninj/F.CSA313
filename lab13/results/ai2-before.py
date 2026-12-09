"""Лаб 13 модулийн pytest тестүүд (спецификац = docstring-ийн oracle)."""
import itertools

import pytest

from calc import gpa, letter_grade, scholarship, total_score


# --------------------------------------------------------------------------
# letter_grade
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "score, expected",
    [
        # F мужийн хоёр хязгаар
        (0, "F"),
        (0.0, "F"),
        (30, "F"),
        (59, "F"),
        (59.99, "F"),
        # D
        (60, "D"),
        (65, "D"),
        (69.99, "D"),
        # C
        (70, "C"),
        (75, "C"),
        (79.99, "C"),
        # B
        (80, "B"),
        (85, "B"),
        (89.99, "B"),
        # A
        (90, "A"),
        (95, "A"),
        (100, "A"),
        (100.0, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000, float("inf"), float("-inf")])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# --------------------------------------------------------------------------
# gpa
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([10], 0.0),
        ([100, 100, 90], 4.0),
        ([95, 85, 75, 65, 55], 2.0),
        ([90, 80], 3.5),
        ([90, 59.99], 2.0),       # хязгаарын дүнгүүд
        ([89.99, 90], 3.5),       # B + A
        ([0, 0, 0], 0.0),
        ((95, 85), 3.5),          # tuple ч хүлээн авна
    ],
)
def test_gpa_values(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_non_integer_average():
    # A, A, B -> 11/3
    assert gpa([90, 95, 80]) == pytest.approx(11 / 3)


@pytest.mark.parametrize("scores", [[], (), ""])
def test_gpa_empty_raises(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize("scores", [[101], [-1], [90, 101], [90, -0.5, 80]])
def test_gpa_invalid_score_propagates_value_error(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# --------------------------------------------------------------------------
# scholarship
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        # 100% босго
        (3.8, 15, False, 100),
        (4.0, 15, False, 100),
        (4.0, 30, False, 100),
        (3.8, 14, False, 70),     # credits нэг дутуу -> 70 түвшин
        (3.79, 15, False, 70),    # gpa бага зэрэг дутуу -> 70
        # 70% босго
        (3.4, 12, False, 70),
        (3.7, 12, False, 70),
        (3.4, 11, False, 50),     # credits дутуу -> 50
        (3.39, 12, False, 50),    # gpa дутуу -> 50
        (3.8, 11, False, 50),
        # 50% босго
        (3.0, 0, False, 50),
        (3.0, 18, False, 50),
        (3.2, 5, False, 50),
        (2.99, 18, False, 0),
        # 0
        (0, 0, False, 0),
        (2.0, 20, False, 0),
        # Зөрчилтэй бол үргэлж 0
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.0, 0, True, 0),
        (0, 0, True, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, violation, expected):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (-1, 15),
        (4.01, 15),
        (5, 15),
        (3.5, -1),
        (3.5, -0.01),
    ],
)
@pytest.mark.parametrize("violation", [False, True])
def test_scholarship_invalid_input_raises(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, violation)


@pytest.mark.parametrize("gpa_val", [0, 4])
def test_scholarship_gpa_range_ends_are_valid(gpa_val):
    assert scholarship(gpa_val, 0, False) in (0, 50, 70, 100)


# --------------------------------------------------------------------------
# total_score
# --------------------------------------------------------------------------
MAXES = dict(att=10, lab=40, quiz1=10, quiz2=10, exam=30)
VALID = dict(att=5, lab=20, quiz1=5, quiz2=5, exam=15)


def test_total_score_all_zero():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_all_max_is_100():
    assert total_score(10, 40, 10, 10, 30) == 100


def test_total_score_typical_sum():
    assert total_score(8, 35, 7, 9, 25) == 84


@pytest.mark.parametrize("field", list(MAXES))
def test_total_score_each_field_upper_bound_valid(field):
    kwargs = {**VALID, field: MAXES[field]}
    result = total_score(**kwargs)
    assert result == sum(VALID.values()) - VALID[field] + MAXES[field]


@pytest.mark.parametrize("field", list(MAXES))
def test_total_score_each_field_lower_bound_valid(field):
    kwargs = {**VALID, field: 0}
    assert total_score(**kwargs) == sum(VALID.values()) - VALID[field]


@pytest.mark.parametrize("field", list(MAXES))
@pytest.mark.parametrize("delta", [0.01, 1, 10])
def test_total_score_above_max_raises(field, delta):
    kwargs = {**VALID, field: MAXES[field] + delta}
    with pytest.raises(ValueError):
        total_score(**kwargs)


@pytest.mark.parametrize("field", list(MAXES))
@pytest.mark.parametrize("bad", [-0.01, -1, -100])
def test_total_score_negative_raises(field, bad):
    kwargs = {**VALID, field: bad}
    with pytest.raises(ValueError):
        total_score(**kwargs)


@pytest.mark.parametrize("lab", [40.01, 41, 45, 50])
def test_total_score_lab_limit_is_40_per_spec(lab):
    """Спецификаци: лаб 0-40. 40-өөс дээш утга ValueError өгөх ёстой."""
    with pytest.raises(ValueError):
        total_score(10, lab, 10, 10, 30)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    list(itertools.product((0, 10), (0, 40), (0, 10), (0, 10), (0, 30))),
)
def test_total_score_always_between_0_and_100(att, lab, quiz1, quiz2, exam):
    """Хүчинтэй оролтын бүх захын хослолд үр дүн 0..100 дотор байна."""
    assert 0 <= total_score(att, lab, quiz1, quiz2, exam) <= 100


@pytest.mark.parametrize("bad_lab", [40.5, 50])
def test_total_score_no_result_above_100(bad_lab):
    """Хэрэв функц ValueError өгөхгүй бол 100-аас их утга буцааж болохгүй."""
    try:
        result = total_score(10, bad_lab, 10, 10, 30)
    except ValueError:
        return
    assert result <= 100
