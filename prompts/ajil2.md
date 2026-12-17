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

## Prompt 2 — Code-only тест

- AI туслах: Claude (Anthropic)
- Загвар: sonner 5.5
- Огноо: 2026-12-17

Дараах Python кодын одоогийн хэрэгжүүлэлтэд үндэслэн pytest нэгжийн тестүүд бич.

Positive, negative, boundary нөхцөлүүдийг хамруул. Тусдаа бизнесийн спецификаци өгөгдөөгүй тул зөвхөн өгсөн кодын үйлдэлд үндэслэ.

Эх кодыг өөрчлөхгүй. validators модулиас функцүүдийг import хийж ашигла.

### AI-д өгсөн код

```python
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

### Claude-ийн түүхий хариулт

```python
"""
validators модулийн нэгжийн тестүүд.

Анхаар: тусдаа бизнесийн спецификаци байхгүй тул эдгээр тестүүд нь
кодын ОДООГИЙН ҮЙЛДЛИЙГ (characterization) тайлбарлана. "Characterization"
гэж тэмдэглэсэн тестүүд нь кодын одоогийн (заримдаа санаандгүй байж болох)
үйлдлийг баталгаажуулж байгаа бөгөөд спецификаци тодорхой болоход
хүлээгдэж буй зан үйлтэй нь тулгаж шинэчлэх шаардлагатай байж болно.
"""
import pytest

from validators import is_valid_email, password_strength


# ---------------------------------------------------------------------------
# is_valid_email
# ---------------------------------------------------------------------------
class TestIsValidEmailPositive:
    @pytest.mark.parametrize(
        "email",
        [
            "user@example.com",
            "first.last@company.mn",
            "user+tag@gmail.com",
            "user@mail.test.com",  # "@test.com"-аар төгсөхгүй (".test.com")
            "user@test.com.mn",    # "@test.com"-аар төгсөхгүй
            "user@test.org",
        ],
    )
    def test_returns_true_for_valid_looking_emails(self, email):
        assert is_valid_email(email) is True


class TestIsValidEmailNegative:
    @pytest.mark.parametrize(
        "email",
        [
            "",
            "userexample.com",
            "plainaddress",
            "user.example.com",
        ],
    )
    def test_returns_false_when_at_sign_missing(self, email):
        assert is_valid_email(email) is False

    @pytest.mark.parametrize(
        "email",
        [
            "user@test.com",
            "john.doe@test.com",
            "@test.com",
        ],
    )
    def test_returns_false_for_test_com_domain(self, email):
        assert is_valid_email(email) is False

    @pytest.mark.parametrize("bad_input", [None, 123, 4.5, ["a@b.com"]])
    def test_raises_type_error_for_non_string_input(self, bad_input):
        # Characterization: төрлийн шалгалт байхгүй тул TypeError шиднэ.
        with pytest.raises(TypeError):
            is_valid_email(bad_input)


class TestIsValidEmailBoundary:
    def test_single_at_sign_is_accepted(self):
        # Characterization: зөвхөн "@" байгаа эсэхийг шалгадаг.
        assert is_valid_email("@") is True

    def test_minimal_address_without_tld_is_accepted(self):
        # Characterization: домэйн/TLD-ийн бүтцийг шалгадаггүй.
        assert is_valid_email("a@b") is True

    def test_multiple_at_signs_are_accepted(self):
        # Characterization
        assert is_valid_email("a@@b.com") is True

    def test_whitespace_only_is_rejected_due_to_missing_at(self):
        assert is_valid_email("   ") is False

    def test_test_com_check_is_case_sensitive(self):
        # Characterization: "@TEST.COM" нь хориглогдоогүй.
        assert is_valid_email("user@TEST.com") is True
        assert is_valid_email("user@Test.Com") is True

    def test_trailing_whitespace_bypasses_test_com_check(self):
        # Characterization: strip хийдэггүй тул төгсгөлийн зай хориг тойрно.
        assert is_valid_email("user@test.com ") is True

    def test_test_com_check_requires_at_directly_before_domain(self):
        # "@test.com"-аар төгсөх нь хангалттай; өмнөх хэсэг нөлөөлөхгүй.
        assert is_valid_email("a@b@test.com") is False


# ---------------------------------------------------------------------------
# password_strength
# ---------------------------------------------------------------------------
class TestPasswordStrengthPositive:
    @pytest.mark.parametrize(
        "pw",
        [
            "abcd1234",
            "Password1",
            "abc123!@#",
            "Qwerty123456",
            "a1" + "!" * 6,  # цифр + үсэг + тэмдэгт
        ],
    )
    def test_strong_when_long_enough_with_digit_and_alpha(self, pw):
        assert password_strength(pw) == "strong"

    @pytest.mark.parametrize(
        "pw",
        [
            "abcdefgh",       # зөвхөн үсэг
            "ABCDEFGHIJ",     # зөвхөн том үсэг
            "12345678",       # зөвхөн цифр
            "!@#$%^&*",       # зөвхөн тэмдэгт
            "1234567!",       # цифр + тэмдэгт, үсэггүй
            "abcdefg!",       # үсэг + тэмдэгт, цифргүй
            "        ",       # 8 хоосон зай
        ],
    )
    def test_medium_when_long_enough_but_missing_digit_or_alpha(self, pw):
        assert password_strength(pw) == "medium"


class TestPasswordStrengthNegative:
    @pytest.mark.parametrize(
        "pw",
        [
            "",
            "a",
            "1",
            "abc",
            "12345",
            "abc123",      # цифр + үсэгтэй ч богино
            "a1b2c3d",     # яг 7 тэмдэгт, цифр + үсэгтэй ч богино
            "!@#$%^&",     # 7 тэмдэгт
        ],
    )
    def test_weak_when_shorter_than_8_characters(self, pw):
        assert password_strength(pw) == "weak"

    @pytest.mark.parametrize("bad_input", [None, 12345678, 3.14])
    def test_raises_type_error_for_non_string_input(self, bad_input):
        # Characterization: len() дээр TypeError шиднэ.
        with pytest.raises(TypeError):
            password_strength(bad_input)


class TestPasswordStrengthBoundary:
    def test_length_7_is_weak_even_with_digit_and_alpha(self):
        assert password_strength("abcdef1") == "weak"

    def test_length_8_with_digit_and_alpha_is_strong(self):
        assert password_strength("abcdefg1") == "strong"

    def test_length_8_alpha_only_is_medium(self):
        assert password_strength("abcdefgh") == "medium"

    def test_length_8_digits_only_is_medium(self):
        assert password_strength("12345678") == "medium"

    def test_length_7_alpha_only_is_weak_not_medium(self):
        assert password_strength("abcdefg") == "weak"

    def test_single_digit_and_single_alpha_among_symbols_is_strong(self):
        assert password_strength("1a!!!!!!") == "strong"

    def test_very_long_password_with_only_alpha_is_medium(self):
        assert password_strength("a" * 1000) == "medium"

    def test_very_long_password_with_digit_and_alpha_is_strong(self):
        assert password_strength("a" * 999 + "1") == "strong"

    def test_cyrillic_letters_count_as_alpha(self):
        # Characterization: str.isalpha() Unicode-д нийцдэг.
        assert password_strength("нууцүг12") == "strong"
        assert password_strength("нууцүгүү") == "medium"

    def test_length_counts_characters_not_bytes(self):
        # 7 кирилл тэмдэгт = 14 байт боловч тэмдэгтээр 7 => weak.
        assert password_strength("нууцүг1") == "weak"

    def test_non_ascii_digits_count_as_digits(self):
        # Characterization: str.isdigit() Unicode цифрийг (жишээ нь араб-инд)
        # мөн цифр гэж тооцно.
        assert password_strength("abcdefg\u0663") == "strong"
        assert password_strength("\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668") == "medium"

```
