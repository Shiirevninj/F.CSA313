"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import check_uniqueness


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

# TODO: U2 болон бусад 5 хэмжүүрийн тестүүд


def test_u2_same_id_different_person():
    rows = rows_of(
        row(),
        row(firstname="Сүх")
    )

    assert check_uniqueness(rows) == [
        (3, "U2 staff_id зөрчил")
    ]


def test_u2_different_ids_are_valid():
    rows = rows_of(
        row(),
        row(staff_id="S10002", firstname="Сүх")
    )

    assert check_uniqueness(rows) == []


def test_u2_same_person_updated_record():
    rows = rows_of(
        row(),
        row(updated_at="2026-08-01")
    )

    assert check_uniqueness(rows) == []


from check_staff import check_completeness


def test_c1_empty_required_email():
    rows = rows_of(row(email=""))
    assert check_completeness(rows) == [
        (2, "C1 email хоосон")
    ]


def test_c1_whitespace_required_field():
    rows = rows_of(row(firstname="   "))
    assert check_completeness(rows) == [
        (2, "C1 firstname хоосон")
    ]


def test_c2_zero_placeholder():
    rows = rows_of(row(ext_phone="0"))
    assert check_completeness(rows) == [
        (2, "C2 ext_phone орлуулагч утга")
    ]


def test_c2_dash_placeholder():
    rows = rows_of(row(room="-"))
    assert check_completeness(rows) == [
        (2, "C2 room орлуулагч утга")
    ]


def test_c2_misspelled_placeholder():
    rows = rows_of(row(room="мэдээлэл байхгvй"))
    assert check_completeness(rows) == [
        (2, "C2 room орлуулагч утга")
    ]


def test_completeness_optional_fields_empty():
    rows = rows_of(row(ext_phone="", room=""))
    assert check_completeness(rows) == []


def test_completeness_clean_row():
    assert check_completeness(rows_of(row())) == []


from check_staff import check_validity


def test_v1_invalid_staff_id():
    assert check_validity(rows_of(row(staff_id="A123"))) == [
        (2, "V1 staff_id формат")
    ]


def test_v2_invalid_email():
    assert check_validity(rows_of(row(email="bold.example.edu"))) == [
        (2, "V2 email формат")
    ]


def test_v2_multiple_emails():
    rows = rows_of(
        row(email="a@example.edu;b@example.edu")
    )
    assert check_validity(rows) == [
        (2, "V2 email формат")
    ]


def test_v3_invalid_phone():
    assert check_validity(rows_of(row(ext_phone="123"))) == [
        (2, "V3 ext_phone формат")
    ]


def test_v3_phone_leading_zero():
    assert check_validity(rows_of(row(ext_phone="0123"))) == []


def test_v4_invalid_room():
    assert check_validity(rows_of(row(room="304A"))) == [
        (2, "V4 room формат")
    ]


def test_v4_valid_cyrillic_room():
    assert check_validity(rows_of(row(room="321а"))) == []


def test_v5_invalid_date_format():
    assert check_validity(rows_of(row(hire_date="2020/09/01"))) == [
        (2, "V5 hire_date формат")
    ]


def test_v5_impossible_date():
    assert check_validity(rows_of(row(hire_date="2025-02-30"))) == [
        (2, "V5 hire_date формат")
    ]


def test_v6_future_hire_date():
    assert check_validity(rows_of(row(hire_date="2026-09-02"))) == [
        (2, "V6 hire_date ирээдүйн огноо")
    ]


def test_v6_boundary_hire_date():
    assert check_validity(rows_of(row(hire_date="2026-09-01"))) == []


def test_v7_invalid_updated_date():
    assert check_validity(rows_of(row(updated_at="2026-13-01"))) == [
        (2, "V7 updated_at формат")
    ]


def test_validity_skips_missing_values():
    rows = rows_of(
        row(email="", ext_phone="0", room="мэдээлэл байхгvй")
    )
    assert check_validity(rows) == []


def test_validity_clean_row():
    assert check_validity(rows_of(row())) == []


from check_staff import check_consistency


def test_s1_latin_letter_in_lastname():
    assert check_consistency(rows_of(row(lastname="Бaт"))) == [
        (2, "S1 lastname бичиглэл")
    ]


def test_s1_leading_space():
    assert check_consistency(rows_of(row(lastname=" Бат"))) == [
        (2, "S1 lastname бичиглэл")
    ]


def test_s2_trailing_space():
    assert check_consistency(rows_of(row(firstname="Болд "))) == [
        (2, "S2 firstname бичиглэл")
    ]


def test_s2_internal_space():
    assert check_consistency(rows_of(row(firstname="Бол д"))) == [
        (2, "S2 firstname бичиглэл")
    ]


def test_s2_latin_letter_in_firstname():
    assert check_consistency(rows_of(row(firstname="Бoлд"))) == [
        (2, "S2 firstname бичиглэл")
    ]


def test_s2_hyphen_allowed():
    assert check_consistency(
        rows_of(row(firstname="Бат-Эрдэнэ"))
    ) == []


def test_s3_invalid_job_title():
    assert check_consistency(rows_of(row(job_title="Teacher"))) == [
        (2, "S3 job_title ангилал")
    ]


def test_s3_valid_job_title():
    assert check_consistency(
        rows_of(row(job_title="Дэд профессор"))
    ) == []


def test_s4_invalid_education():
    assert check_consistency(rows_of(row(education="MSc"))) == [
        (2, "S4 education ангилал")
    ]


def test_s4_lowercase_education():
    assert check_consistency(rows_of(row(education="магистр"))) == [
        (2, "S4 education ангилал")
    ]


def test_s4_trailing_space():
    assert check_consistency(rows_of(row(education="Магистр "))) == [
        (2, "S4 education ангилал")
    ]


def test_consistency_skips_missing_values():
    rows = rows_of(
        row(firstname="", education="-")
    )
    assert check_consistency(rows) == []


def test_consistency_clean_row():
    assert check_consistency(rows_of(row())) == []


from check_staff import check_accuracy


TEST_UNITS = {
    "U01": "Компьютерийн ухааны тэнхим",
    "U02": "Программ хангамжийн тэнхим"
}


def test_a1_unknown_unit_id():
    rows = rows_of(row(unit_id="U99"))

    assert check_accuracy(rows, TEST_UNITS) == [
        (2, "A1 unit_id лавлахад байхгүй")
    ]


def test_a2_wrong_unit_name():
    rows = rows_of(
        row(unit_name="Программ хангамжийн тэнхим")
    )

    assert check_accuracy(rows, TEST_UNITS) == [
        (2, "A2 unit_name лавлахтай зөрсөн")
    ]


def test_a2_unit_name_trailing_space():
    rows = rows_of(
        row(unit_name="Компьютерийн ухааны тэнхим ")
    )

    assert check_accuracy(rows, TEST_UNITS) == [
        (2, "A2 unit_name лавлахтай зөрсөн")
    ]


def test_accuracy_missing_unit_id():
    rows = rows_of(row(unit_id=""))
    assert check_accuracy(rows, TEST_UNITS) == []


def test_accuracy_missing_unit_name():
    rows = rows_of(row(unit_name="-"))
    assert check_accuracy(rows, TEST_UNITS) == []


def test_accuracy_second_valid_unit():
    rows = rows_of(
        row(
            unit_id="U02",
            unit_name="Программ хангамжийн тэнхим"
        )
    )

    assert check_accuracy(rows, TEST_UNITS) == []


def test_accuracy_clean_row():
    assert check_accuracy(
        rows_of(row()), TEST_UNITS
    ) == []


from check_staff import check_timeliness


def test_t1_old_record():
    rows = rows_of(row(updated_at="2023-05-01"))

    assert check_timeliness(rows) == [
        (2, "T1 updated_at хуучирсан")
    ]


def test_t1_one_day_before_boundary():
    rows = rows_of(row(updated_at="2024-08-31"))

    assert check_timeliness(rows) == [
        (2, "T1 updated_at хуучирсан")
    ]


def test_t1_exact_boundary():
    rows = rows_of(row(updated_at="2024-09-01"))
    assert check_timeliness(rows) == []


def test_t1_one_day_after_boundary():
    rows = rows_of(row(updated_at="2024-09-02"))
    assert check_timeliness(rows) == []


def test_timeliness_missing_date():
    rows = rows_of(row(updated_at=""))
    assert check_timeliness(rows) == []


def test_timeliness_placeholder():
    rows = rows_of(row(updated_at="-"))
    assert check_timeliness(rows) == []


def test_timeliness_invalid_date():
    rows = rows_of(row(updated_at="2024-02-30"))
    assert check_timeliness(rows) == []


def test_timeliness_clean_row():
    assert check_timeliness(rows_of(row())) == []


from check_staff import k_anonymity


def test_k_anonymity_single_record():
    assert k_anonymity(rows_of(row())) == [2]


def test_k_anonymity_shared_combination():
    rows = rows_of(
        row(),
        row(staff_id="S10002", firstname="Сүх")
    )

    assert k_anonymity(rows) == []


def test_k_anonymity_unique_combination():
    rows = rows_of(
        row(),
        row(staff_id="S10002"),
        row(
            staff_id="S10003",
            job_title="Профессор",
            education="Доктор"
        )
    )

    assert k_anonymity(rows) == [4]


def test_k_anonymity_all_unique():
    rows = rows_of(
        row(),
        row(staff_id="S10002", education="Доктор")
    )

    assert k_anonymity(rows) == [2, 3]


def test_k_anonymity_empty_dataset():
    assert k_anonymity([]) == []
