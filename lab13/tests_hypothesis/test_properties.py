from hypothesis import given, strategies as st
import pytest
import calc


# 1. Output set
@given(score=st.integers(0, 100))
def test_letter_grade_valid_set(score):
    assert calc.letter_grade(score) in {
        "A", "B", "C", "D", "F"
    }


# 2. Exception contract
@given(score=st.one_of(
    st.integers(-100, -1),
    st.integers(101, 200)
))
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 3. Range invariant
@given(scores=st.lists(
    st.integers(0, 100),
    min_size=1,
    max_size=20
))
def test_gpa_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 4. Metamorphic property
@given(scores=st.lists(
    st.integers(0, 100),
    min_size=1,
    max_size=20
))
def test_gpa_order_independent(scores):
    assert calc.gpa(scores) == pytest.approx(
        calc.gpa(list(reversed(scores)))
    )


# 5. Output set
@given(
    gpa_val=st.floats(0, 4),
    credits=st.integers(0, 40),
    violation=st.booleans()
)
def test_scholarship_valid_set(
    gpa_val, credits, violation
):
    assert calc.scholarship(
        gpa_val, credits, violation
    ) in {0, 50, 70, 100}


# 6. Invariant
@given(
    gpa_val=st.floats(0, 4),
    credits=st.integers(0, 40)
)
def test_violation_no_scholarship(
    gpa_val, credits
):
    assert calc.scholarship(
        gpa_val, credits, True
    ) == 0


# 7. Monotonicity
@given(
    gpa1=st.floats(0, 4),
    gpa2=st.floats(0, 4),
    credits=st.integers(0, 40)
)
def test_scholarship_monotonic(
    gpa1, gpa2, credits
):
    low, high = sorted([gpa1, gpa2])

    assert calc.scholarship(
        low, credits, False
    ) <= calc.scholarship(
        high, credits, False
    )


# 8. Range invariant
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_total_score_range(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(
        att, lab, quiz1, quiz2, exam
    )
    assert 0 <= result <= 100


# 9. Exception contract - wide input range
@given(
    att=st.integers(-5, 15),
    lab=st.integers(-5, 60),
    quiz1=st.integers(-5, 15),
    quiz2=st.integers(-5, 15),
    exam=st.integers(-5, 40)
)
def test_total_score_invalid(
    att, lab, quiz1, quiz2, exam
):
    valid = (
        0 <= att <= 10
        and 0 <= lab <= 40
        and 0 <= quiz1 <= 10
        and 0 <= quiz2 <= 10
        and 0 <= exam <= 30
    )

    if not valid:
        with pytest.raises(ValueError):
            calc.total_score(
                att, lab, quiz1, quiz2, exam
            )


# 10. Metamorphic property
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_total_score_quiz_swap(
    att, lab, quiz1, quiz2, exam
):
    assert calc.total_score(
        att, lab, quiz1, quiz2, exam
    ) == calc.total_score(
        att, lab, quiz2, quiz1, exam
    )
