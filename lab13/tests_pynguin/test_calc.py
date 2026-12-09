#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_41 = calc_.gpa(scores=[True])
    assert var_41 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    var_12 = calc_.letter_grade(score=False)
    assert var_12 == "F"


def test_2():
    var_6 = calc_.scholarship(
        gpa_val=False, credits=26.74, has_violation=b"\x83\x11\x92\x86\xedUS\x8e2"
    )
    assert var_6 == 0


def test_3():
    var_6 = calc_.scholarship(gpa_val=2, credits=80, has_violation=None)
    assert var_6 == 0
    var_34 = calc_.scholarship(gpa_val=3.8, credits=var_6, has_violation={})
    assert var_34 == 50
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=var_34, credits=var_34, has_violation=[False, 2, False]
        )


def test_4():
    var_6 = calc_.scholarship(gpa_val=2, credits=80, has_violation=None)
    assert var_6 == 0
    var_16 = calc_.total_score(
        att=var_6, lab=var_6, quiz1=var_6, quiz2=var_6, exam=var_6
    )
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=(-1862.61, "g5\t\x0bKTq'?,C&", True))


def test_5():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-742, lab="\t2p.@T\\", quiz1=bool, quiz2="p94:", exam=-597.75
        )


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x07!H\xf4")


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[65, False, 848.06])


def test_8():
    var_6 = calc_.scholarship(gpa_val=2, credits=80, has_violation=None)
    assert var_6 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_6)


def test_9():
    var_6 = calc_.scholarship(gpa_val=2, credits=80, has_violation=None)
    assert var_6 == 0
    var_16 = calc_.total_score(
        att=var_6, lab=var_6, quiz1=var_6, quiz2=var_6, exam=var_6
    )
    assert var_16 == 0


def test_10():
    var_32 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=576.27, lab=var_32, quiz1=[-1379], quiz2=var_32, exam=var_32
        )


def test_11():
    with pytest.raises(ValueError):
        calc_.total_score(att=3.0, lab=710.94, quiz1=tuple, quiz2=("6!w;h",), exam={})


def test_12():
    var_0 = lambda *args, **kwargs: -597
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-3800.16, credits=var_0, has_violation=var_0)


def test_13():
    var_6 = calc_.scholarship(gpa_val=2, credits=80, has_violation=None)
    assert var_6 == 0


def test_14():
    var_6 = calc_.scholarship(
        gpa_val=False, credits=26.74, has_violation=b"\x83\x11\x92\x86\xedUS\x8e2"
    )
    assert var_6 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_6, credits=-699.03, has_violation=tuple)


def test_15():
    var_6 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_6, lab=-2068.42, quiz1=hash, quiz2=[], exam=3.0)


def test_16():
    var_6 = calc_.scholarship(gpa_val=2, credits=80, has_violation=None)
    assert var_6 == 0
    var_16 = calc_.scholarship(gpa_val=3.0, credits=False, has_violation=var_6)
    assert var_16 == 50


def test_17():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"V\x9b\x9e\x11\xd6")


def test_18():
    var_6 = calc_.scholarship(gpa_val=2, credits=80, has_violation=None)
    assert var_6 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_6, lab=var_6, quiz1=61.35, quiz2=var_6, exam=var_6)


def test_19():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"M+[\xf3@\x80w\xce\x8c\xd9\xf9{\xe5")


def test_20():
    var_6 = calc_.scholarship(gpa_val=2, credits=80, has_violation=None)
    assert var_6 == 0
    var_34 = calc_.scholarship(gpa_val=3.8, credits=var_6, has_violation={})
    assert var_34 == 50


def test_21():
    var_6 = calc_.scholarship(gpa_val=2, credits=80, has_violation=None)
    assert var_6 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_6, lab=var_6, quiz1=var_6, quiz2=1326, exam=set())


def test_22():
    var_6 = calc_.scholarship(gpa_val=2, credits=80, has_violation=None)
    assert var_6 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_6, lab=var_6, quiz1=var_6, quiz2=-351.1, exam=var_6)


def test_23():
    var_6 = True
    var_39 = calc_.scholarship(gpa_val=3.0, credits=False, has_violation=var_6)
    assert var_39 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_6,
            lab=var_6,
            quiz1=-685.97,
            quiz2=complex(-1599.0, 1574.0),
            exam=None,
        )


@pytest.mark.xfail(strict=True)
def test_24():
    var_6 = 21.82256763425389
    var_34 = calc_.scholarship(gpa_val=3.8, credits=var_6, has_violation={})
    assert var_34 == 100
    calc_.letter_grade(score=complex(3427.0595, -500.7))


@pytest.mark.xfail(strict=True)
def test_25():
    var_6 = 12.591663694389354
    var_45 = calc_.scholarship(gpa_val=3.8, credits=var_6, has_violation={})
    assert var_45 == 70
    var_52 = list
    calc_.scholarship(gpa_val=var_52, credits=var_45, has_violation=None)


def test_26():
    var_6 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_6, lab=var_6, quiz1=var_6, quiz2=var_6, exam=-3768)


def test_27():
    var_6 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_6, lab=var_6, quiz1=var_6, quiz2=var_6, exam=207)
