#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    found = []
    seen = set()
    seen_ids = {}

    for n, r in rows:
        # U1: Яг ижил мөр
        key = tuple(r.values())

        if key in seen:
            found.append((n, "U1 яг ижил мөр"))

        seen.add(key)

        # U2: Нэг ID өөр хүнд олгогдсон
        staff_id = r["staff_id"]
        person = (r["lastname"], r["firstname"])

        if staff_id.strip() in ("", "-", "0"):
            continue

        if staff_id in seen_ids:
            if seen_ids[staff_id] != person:
                found.append((n, "U2 staff_id зөрчил"))
        else:
            seen_ids[staff_id] = person

    return found


# ------------------------------------------------------------------ Completeness
REQUIRED_FIELDS = (
    "staff_id", "lastname", "firstname",
    "unit_id", "unit_name", "job_title",
    "education", "email", "hire_date",
    "updated_at"
)

PLACEHOLDERS = {
    "0",
    "-",
    "мэдээлэл байхгүй",
    "мэдээлэл байхгvй"
}


def is_placeholder(value):
    return value.strip().lower() in PLACEHOLDERS


def is_missing(value):
    return not value.strip() or is_placeholder(value)


def check_completeness(rows):
    found = []

    for n, r in rows:
        for field, value in r.items():

            # C1: Заавал бөглөх талбар хоосон
            if field in REQUIRED_FIELDS and not value.strip():
                found.append((n, f"C1 {field} хоосон"))

            # C2: Орлуулагч утга
            elif is_placeholder(value):
                found.append((n, f"C2 {field} орлуулагч утга"))

    return found


# ------------------------------------------------------------------ Validity
def parse_date(value):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return None

    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def check_validity(rows):
    found = []

    for n, r in rows:

        # V1: Staff ID формат
        value = r["staff_id"]

        if not is_missing(value):
            if not re.fullmatch(r"S[0-9]{5}", value):
                found.append((n, "V1 staff_id формат"))

        # V2: И-мэйл формат
        value = r["email"]

        if not is_missing(value):
            if not re.fullmatch(
                r"[^@\s,;]+@[^@\s,;.]+(?:\.[^@\s,;.]+)+",
                value
            ):
                found.append((n, "V2 email формат"))

        # V3: Дотоод утас
        value = r["ext_phone"]

        if not is_missing(value):
            if not re.fullmatch(r"[0-9]{4}", value):
                found.append((n, "V3 ext_phone формат"))

        # V4: Өрөөний дугаар
        value = r["room"]

        if not is_missing(value):
            if not re.fullmatch(r"[0-9]{3}[а-яёөү]?", value):
                found.append((n, "V4 room формат"))

        # V5, V6: Ажилд орсон огноо
        value = r["hire_date"]

        if not is_missing(value):
            parsed = parse_date(value)

            if parsed is None:
                found.append((n, "V5 hire_date формат"))

            elif parsed > AS_OF:
                found.append((n, "V6 hire_date ирээдүйн огноо"))

        # V7: Шинэчилсэн огноо
        value = r["updated_at"]

        if not is_missing(value):
            if parse_date(value) is None:
                found.append((n, "V7 updated_at формат"))

    return found


# ------------------------------------------------------------------ Consistency
JOB_TITLES = {
    "Профессор",
    "Дэд профессор",
    "Ахлах багш",
    "Багш",
    "Туслах багш",
    "Мэргэжилтэн",
    "Ахлах мэргэжилтэн",
    "Нягтлан бодогч",
    "Номын санч",
    "Инженер",
    "Менежер"
}

EDUCATION_LEVELS = {
    "Бакалавр",
    "Магистр",
    "Доктор"
}


def valid_name(value):
    return re.fullmatch(
        r"[А-Яа-яЁёӨөҮү-]+", value
    ) is not None and any(c.isalpha() for c in value)


def check_consistency(rows):
    found = []

    for n, r in rows:

        # S1: Овгийн бичиглэл
        value = r["lastname"]

        if not is_missing(value):
            if not valid_name(value):
                found.append((n, "S1 lastname бичиглэл"))

        # S2: Нэрийн бичиглэл
        value = r["firstname"]

        if not is_missing(value):
            if not valid_name(value):
                found.append((n, "S2 firstname бичиглэл"))

        # S3: Албан тушаалын ангилал
        value = r["job_title"]

        if not is_missing(value):
            if value not in JOB_TITLES:
                found.append((n, "S3 job_title ангилал"))

        # S4: Боловсролын ангилал
        value = r["education"]

        if not is_missing(value):
            if value not in EDUCATION_LEVELS:
                found.append((n, "S4 education ангилал"))

    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []

    for n, r in rows:
        unit_id = r["unit_id"]
        unit_name = r["unit_name"]

        # Дутуу утгыг давхар тоолохгүй
        if is_missing(unit_id):
            continue

        # A1: Лавлахад байхгүй нэгжийн ID
        if unit_id not in units:
            found.append((n, "A1 unit_id лавлахад байхгүй"))
            continue

        # A2: Нэгжийн нэр лавлахтай зөрсөн
        if not is_missing(unit_name):
            if unit_name != units[unit_id]:
                found.append((n, "A2 unit_name лавлахтай зөрсөн"))

    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    found = []
    cutoff = date(AS_OF.year - 2, AS_OF.month, AS_OF.day)

    for n, r in rows:
        value = r["updated_at"]

        # Completeness зөрчлийг давхар тоолохгүй
        if is_missing(value):
            continue

        parsed = parse_date(value)

        # Validity зөрчлийг давхар тоолохгүй
        if parsed is None:
            continue

        # T1: Хоёр жилээс илүү хуучирсан
        if parsed < cutoff:
            found.append((n, "T1 updated_at хуучирсан"))

    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    combinations = Counter(
        tuple(r[field] for field in qi)
        for _, r in rows
    )

    return [
        n for n, r in rows
        if combinations[
            tuple(r[field] for field in qi)
        ] == 1
    ]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
