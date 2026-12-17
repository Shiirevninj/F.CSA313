# Ажил 2 — AI нэгжийн тест

- AI туслах: ChatGPT (OpenAI)
- Загвар: GPT-6.2
- Огноо: 2026-12-17

## Prompt 1 — Спецификацид суурилсан тест

validators.py файлын docstring нь бизнесийн спецификаци,
харин функцүүд нь хэрэгжүүлэлт юм.

Файлыг бүтнээр нь шинжилж pytest тестүүд бич.
Код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН дагуу бич.
Positive, negative, boundary нөхцөлүүдийг хамруул.
Тодорхойгүй шаардлагыг тусад нь тайлбарла.
Эх кодыг өөрчлөхгүй.

## AI-д өгсөн эх файл

```python
"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ (бизнесийн шаардлага):
  is_valid_email(email):
    1. '@' тэмдэгт яг НЭГ байх ёстой.
    2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой (домэйн: b.co г.м).
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг (дотоод тестийн домэйн тул) хүлээж авахгүй.
    Бүгд биелвэл True, эс бөгөөс False.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй

АНХААР: Хэрэгжүүлэлт спецификациас зөрсөн байж болно —
AI-гаар тест бичүүлээд аль нь буруугаа олох нь таны ажил.
"""


def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

## AI-ийн хариулт

Спецификацид үндэслэн нийт 25 параметрчилсэн тест
боловсруулсан. Үүнээс 13 нь и-мэйл, 12 нь нууц үгийн
хүчийг шалгана.

### Тодорхойгүй нөхцөлүүд

- a@.com: Спецификацид домэйнд дор хаяж нэг цэг
  байхыг шаардсан боловч цэгийн өмнөх хэсгийг
  тодорхойлоогүй. Шууд утгаар True гэж үзсэн.

- A@TEST.COM: Домэйны том, жижиг үсгийн ялгааг
  тодорхойлоогүй. Домэйныг үсгийн хэмжээнээс үл
  хамааран шалгах тайлбарыг сонгож False гэж үзсэн.

Эдгээр нь AI-ийн санал бөгөөд оюутан хянаж,
эцсийн шийдвэрийг үндэслэлтэй гаргана.

## AI-ийн үүсгэсэн тестийн код

```python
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
```
