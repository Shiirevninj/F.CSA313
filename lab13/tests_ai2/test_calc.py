"""calc.py модулийн pytest тестүүд (спецификац = модулийн docstring-ийн oracle).

Тэмдэглэл: `total_score` дахь `lab` хязгаар спецификацид 40 байх ёстой боловч
кодонд 50 гэж суулгасан (зориудын алдаа). `test_total_score_above_max_raises[lab-*]`
тестүүд энэ алдааг илрүүлж байгаа тул кодыг засах хүртэл УНАНА — энэ нь зөв.
"""
import itertools
import math

import pytest

from calc import gpa, letter_grade, scholarship, total_score

NAN = float("nan")


def below(x):
    """x-ээс яг нэг float алхмаар бага утга (заагийн дор талыг шалгана)."""
    return math.nextafter(x, 0)


# --------------------------------------------------------------------------
# letter_grade
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "score, expected",
    [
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
        # float-ийн хамгийн ойрхон доод талын утга: заагийн нөхцөл `>=` гэдгийг баталгаажуулна
        (below(60), "F"),
        (below(70), "D"),
        (below(80), "C"),
        (below(90), "B"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize(
    "score", [-0.01, -1, 100.01, 1000, float("inf"), float("-inf")]
)
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError, match="0-100"):
        letter_grade(score)


# --------------------------------------------------------------------------
# gpa
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "scores, expected",
    [
        # үсэг бүрийн оноог тус тусад нь тогтооно (B/C солигдсон алдааг барина)
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([10], 0.0),
        # голчийн арифметик
        ([90, 80], 3.5),
        ([95, 85, 75, 65, 10], 2.0),
        # заагийн оноонууд өөр өөр үсэг өгнө
        ([90, 59.99], 2.0),     # A + F
        ([89.99, 90], 3.5),     # B + A
        ((95, 85), 3.5),        # tuple ч хүлээн авна
    ],
)
def test_gpa_values(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_result_is_true_division():
    # A, A, B = 11/3. Бүхэл хуваалт (//) бол 3 болно.
    assert gpa([90, 95, 80]) == pytest.approx(11 / 3)


@pytest.mark.parametrize("scores", [[], (), ""])
def test_gpa_empty_raises(scores):
    with pytest.raises(ValueError, match="Дүнгүй"):
        gpa(scores)


@pytest.mark.parametrize("scores", [[101], [-1], [90, -0.5, 80]])
def test_gpa_invalid_score_propagates_value_error(scores):
    with pytest.raises(ValueError, match="0-100"):
        gpa(scores)


# --------------------------------------------------------------------------
# scholarship
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # 100% түвшин: хоёр нөхцөл тус бүр заагтай
        (3.8, 15, 100),
        (4.0, 15, 100),
        (3.8, 14, 70),             # credits нэг дутуу -> 70
        (below(3.8), 15, 70),      # gpa заагаас дор -> 70
        # 70% түвшин
        (3.4, 12, 70),
        (3.4, 11, 50),             # credits дутуу -> 50
        (3.8, 11, 50),             # өндөр gpa ч credits дутвал 50
        (below(3.4), 12, 50),      # gpa заагаас дор -> 50
        # 50% түвшин
        (3.0, 0, 50),
        (below(3.0), 20, 0),       # gpa заагаас дор -> 0 (credits хэчнээн ч)
        # 0 ба оролтын хүрээний хоёр тал (яг утгатай)
        (0, 0, 0),
        (4, 0, 50),
        (0, 100, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (4.0, 20),   # 100 түвшний нөхцөл хангана
        (3.8, 15),   # 100 түвшний яг заагт
        (3.4, 12),   # 70 түвшний яг заагт
        (3.0, 0),    # 50 түвшний яг заагт
    ],
)
def test_scholarship_violation_always_zero(gpa_val, credits):
    """Зөрчил нь түвшин бүрээс түрүүнд шалгагдана."""
    assert scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.01, 15), (4.01, 15), (3.5, -1), (3.5, -0.01)],
)
@pytest.mark.parametrize("violation", [False, True])
def test_scholarship_invalid_input_raises(gpa_val, credits, violation):
    """Зөрчилтэй байсан ч оролтын шалгалт эхэлж ажиллана."""
    with pytest.raises(ValueError, match="Буруу"):
        scholarship(gpa_val, credits, violation)


# --------------------------------------------------------------------------
# total_score
# --------------------------------------------------------------------------
# Хүчинтэй суурь оролт (орлуулалтад ашиглана)
VALID = dict(att=5, lab=20, quiz1=5, quiz2=5, exam=15)

# Талбар бүрийн алдааны мессежийн түлхүүр үг
FIELD_MSG = dict(att="Ирц", lab="Лаб", quiz1="Сорил", quiz2="Сорил", exam="Шалгалт")


def test_total_score_all_zero():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_all_max_is_100():
    assert total_score(10, 40, 10, 10, 30) == 100


def test_total_score_typical_sum():
    assert total_score(8, 35, 7, 9, 25) == 84


def test_total_score_each_argument_counted_exactly_once():
    # Хоёртын жин (1, 2, 4, 8, 16): аргумент орхигдсон/давхар нэмэгдсэн бол нийлбэр өөрчлөгдөнө.
    assert total_score(1, 2, 4, 8, 16) == 31


@pytest.mark.parametrize(
    "field, value",
    [
        ("att", 10.01),
        ("lab", 40.01),   # спецификацийн дагуу ValueError (одоогийн код 50 хүртэл зөвшөөрнө)
        ("lab", 41),
        ("lab", 50),
        ("quiz1", 10.01),
        ("quiz2", 10.01),
        ("exam", 30.01),
    ],
)
def test_total_score_above_max_raises(field, value):
    with pytest.raises(ValueError, match=FIELD_MSG[field]):
        total_score(**{**VALID, field: value})


@pytest.mark.parametrize("field", list(FIELD_MSG))
def test_total_score_negative_raises(field):
    with pytest.raises(ValueError, match=FIELD_MSG[field]):
        total_score(**{**VALID, field: -0.01})


def test_total_score_always_within_0_100_for_valid_corners():
    """Хүчинтэй оролтын бүх захын хослол (2^5 = 32) дээр 0 <= үр дүн <= 100."""
    ranges = [(0, 10), (0, 40), (0, 10), (0, 10), (0, 30)]
    for args in itertools.product(*ranges):
        result = total_score(*args)
        assert 0 <= result <= 100, f"{args} -> {result}"


# --------------------------------------------------------------------------
# NaN: спецификацийн цоорхой (кодыг уншаад дүгнэсэн).
# Харьцуулалт бүр NaN дээр False өгдөг тул шалгалтаас гулсаж ValueError гарахгүй.
# Код засагдахад strict xfail нь анхааруулга болно.
# --------------------------------------------------------------------------
@pytest.mark.xfail(strict=True, reason="NaN хүрээний шалгалтад баригдахгүй")
@pytest.mark.parametrize(
    "call",
    [
        lambda: letter_grade(NAN),
        lambda: scholarship(NAN, 15, False),
        lambda: scholarship(3.5, NAN, False),
        lambda: total_score(NAN, 0, 0, 0, 0),
    ],
    ids=["letter_grade", "scholarship_gpa", "scholarship_credits", "total_score_att"],
)
def test_nan_input_rejected(call):
    with pytest.raises(ValueError):
        call()