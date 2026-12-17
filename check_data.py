import csv
import sys
import re

filename = sys.argv[1]

with open(filename, encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

issues = []
seen_emails = {}

print(f"Файл: {filename}")
print(f"Нийт хэрэглэгч: {len(rows)}")

# 1. Мөрийн тоо шалгах
if len(rows) != 20:
    issues.append(
        f"Мөрийн тоо буруу: {len(rows)}, байх ёстой: 20"
    )

for line, row in enumerate(rows, start=2):
    email = (row.get("email") or "").strip()
    age = (row.get("age") or "").strip()

    # 2. И-мэйлийн давхардал шалгах
    if email:
        if email in seen_emails:
            issues.append(
                f"Мөр {seen_emails[email]}, {line}: "
                f"{email} давхардсан"
            )
        else:
            seen_emails[email] = line

    # 3. И-мэйлийн формат шалгах
    if email and not re.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+", email
    ):
        issues.append(
            f"Мөр {line}: email={email} — формат буруу"
        )

    # 4. Насны муж шалгах
    if age:
        try:
            age_number = int(age)

            if not 0 < age_number < 120:
                issues.append(
                    f"Мөр {line}: age={age} — мужаас гадуур"
                )

        except ValueError:
            issues.append(
                f"Мөр {line}: age={age} — бүхэл тоо биш"
            )

    # 5. Хоосон талбар шалгах
    for field in ["name", "email", "age", "country", "role"]:
        if not (row.get(field) or "").strip():
            issues.append(
                f"Мөр {line}: {field} — хоосон талбар"
            )

# Үр дүн хэвлэх
for issue in issues:
    print(issue)

print(f"Нийт асуудал: {len(issues)}")

if not issues:
    print("Өгөгдөл бүх шалгалтыг давлаа.")
