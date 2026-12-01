# Лаборатори №11 — Mutation Testing

## Оюутны мэдээлэл

- Нэр: Шийрэвнинж
- Оюутны код: B232270049
- Хичээл: F.CSA313
- Үйлдлийн систем: Debian Linux
- PIT: 1.16.1

## Ажлын орчин

```text
openjdk version "21.0.13" 2026-10-20
OpenJDK Runtime Environment (build 21.0.13+9-1-deb13u2-Debian)
OpenJDK 64-Bit Server VM (build 21.0.13+9-1-deb13u2-Debian, mixed mode, sharing)
[1mApache Maven 3.9.9]
Maven home: /usr/share/maven
Java version: 21.0.13, vendor: Debian, runtime: /usr/lib/jvm/java-21-openjdk-amd64
Default locale: en_US, platform encoding: UTF-8
OS name: "linux", version: "6.12.117+deb13-amd64", arch: "amd64", family: "unix"
```

## 1. Эхний хэмжилт

### JaCoCo хамралт

| Үзүүлэлт | Үр дүн |
|---|---|
| Instruction Coverage | 152/152 (100%) |
| Line Coverage | 25/25 (100%) |
| Branch Coverage | 38/41 (92.68%) |
| Method Coverage | 4/4 (100%) |

![JaCoCo эхний хэмжилт](results/jacoco-start.png)

### PIT Mutation Testing

| Үзүүлэлт | Үр дүн |
|---|---|
| Generated mutations | 63 |
| Killed | 17 |
| Survived | 46 |
| No coverage | 0 |
| Mutation Coverage | 27% |
| Test Strength | 27% |

![PIT эхний хэмжилт](results/pit-start.png)

PIT гаралт:

> Generated 63 mutations Killed 17 (27%)

### Эхний ажиглалт

JaCoCo-ийн Line Coverage 100% байгаа боловч
PIT-ийн Mutation Coverage ердөө 27% байна.
Энэ нь тестүүд кодын бүх мөрийг ажиллуулсан ч
өөрчлөгдсөн зан төлөвийг хангалттай шалгаж
чадахгүй байгааг харуулж байна.
Иймээс кодын хамралт өндөр байх нь тестийн
чанар өндөр гэсэн баталгаа биш юм.

### Нотолгооны файлууд

- [Maven verify](results/mvn-verify-start.txt)
- [JaCoCo CSV](results/jacoco-start.csv)
- [PIT гаралт](results/pit-start.txt)


## 2. Хэсэг A — Амьд мутантуудын ангилал

PIT-ийн эхний хэмжилтээр 63 мутантаас 17 нь
устаж, 46 мутант амьд үлдсэн.

### Мутацийн төрлийн товчлол

- Boundary: changed conditional boundary
- True: removed conditional - replaced comparison check with true
- False: removed conditional - replaced comparison check with false
- Empty: replaced return value with ""
- Equal True: removed conditional - replaced equality check with true
- Equal False: removed conditional - replaced equality check with false
- Zero: replaced return value with 0 эсвэл 0.0d

### letterGrade() — 19 амьд мутант

| Мөр | Мутаци | Тоо | Ангилал | Үндэслэл ба авах арга хэмжээ |
|---|---|---:|---|---|
| 20 | Boundary | 2 | Тест дутуу | 0 болон 100 оноог хүчингүй болгох тул эдгээр утгыг шалгана. |
| 23 | Boundary | 1 | Тест дутуу | 90 онооны дүн A биш B болох тул 90-ийг шалгана. |
| 23 | True, False | 2 | Тест дутуу | A дүнгийн нөхцөлийн үр дүн өөрчлөгдөх тул яг үсгэн дүнг шалгана. |
| 23 | Empty | 1 | Тест дутуу | A-ийн оронд хоосон тэмдэгт мөр буцаах тул assertEquals ашиглана. |
| 24 | Boundary | 1 | Тест дутуу | 80 оноо B биш C болох тул зааг утгыг шалгана. |
| 24 | True, False | 2 | Тест дутуу | B дүнгийн нөхцөл өөрчлөгдөх тул яг үсгэн дүнг шалгана. |
| 24 | Empty | 1 | Тест дутуу | B-ийн оронд хоосон утга буцаах тул assertEquals ашиглана. |
| 25 | Boundary | 1 | Тест дутуу | 70 оноо C биш D болох тул зааг утгыг шалгана. |
| 25 | True, False | 2 | Тест дутуу | C дүнгийн нөхцөл өөрчлөгдөх тул яг үсгэн дүнг шалгана. |
| 25 | Empty | 1 | Тест дутуу | C-ийн оронд хоосон утга буцаах тул assertEquals ашиглана. |
| 26 | Boundary | 1 | Тест дутуу | 60 оноо D биш F болох тул зааг утгыг шалгана. |
| 26 | True, False | 2 | Тест дутуу | D дүнгийн нөхцөл өөрчлөгдөх тул яг үсгэн дүнг шалгана. |
| 26 | Empty | 1 | Тест дутуу | D-ийн оронд хоосон утга буцаах тул assertEquals ашиглана. |
| 27 | Empty | 1 | Тест дутуу | F-ийн оронд хоосон утга буцаах тул assertEquals ашиглана. |

### gpa() — 4 амьд мутант

| Мөр | Мутаци | Тоо | Ангилал | Үндэслэл ба авах арга хэмжээ |
|---|---|---:|---|---|
| 36 | Changed switch default to be first case | 1 | Тест дутуу | F дүнгийн голч өөрчлөгдөх боломжтой тул F-ийн голч 0.0 болохыг шалгана. |
| 38 | Replaced double addition with subtraction | 1 | Тест дутуу | B дүнгийн 3 оноог нэмэхийн оронд хасах тул яг голчийг шалгана. |
| 40 | Replaced double addition with subtraction | 1 | Тест дутуу | D дүнгийн 1 оноог нэмэхийн оронд хасах тул яг голчийг шалгана. |
| 44 | Replaced double return with 0.0d | 1 | Тест дутуу | Эерэг голчийн оронд 0.0 буцаах тул assertEquals ашиглана. |

### scholarship() — 23 амьд мутант

| Мөр | Мутаци | Тоо | Ангилал | Үндэслэл ба авах арга хэмжээ |
|---|---|---:|---|---|
| 48 | Boundary | 2 | Тест дутуу | GPA 0 эсвэл кредит 0 гэсэн хүчинтэй оролтыг хүчингүй болгох тул зааг утгуудыг шалгана. |
| 48 | True | 1 | Тест дутуу | Сөрөг GPA-ийн шалгалт алдагдах боломжтой тул GPA -0.1 утгад exception шалгана. |
| 51 | Equal True, Equal False | 2 | Тест дутуу | Сахилгын зөрчлийн нөхцөл өөрчлөгдөх тул зөрчилтэй болон зөрчилгүй үеийн яг хувийг шалгана. |
| 52 | Zero | 1 | Тест дутуу | 100 хувийн оронд 0 буцаах тул assertEquals(100, ...) ашиглана. |
| 52 | True | 2 | Тест дутуу | GPA болон кредитийн шаардлагын аль нэг өөрчлөгдөх тул хоёр нөхцөлийг тусад нь шалгана. |
| 52 | False | 2 | Тест дутуу | 100 хувийн тэтгэлгийн шийдвэр өөрчлөгдөх тул яг хувийг шалгана. |
| 52 | Boundary | 2 | Тест дутуу | GPA 3.8 болон кредит 15 дээр шийдвэр өөрчлөгдөх тул зааг тест нэмнэ. |
| 53 | Zero | 1 | Тест дутуу | 70 хувийн оронд 0 буцаах тул assertEquals(70, ...) ашиглана. |
| 53 | True | 2 | Тест дутуу | GPA болон кредитийн шаардлага өөрчлөгдөх тул нөхцөл тус бүрийг шалгана. |
| 53 | False | 2 | Тест дутуу | 70 хувийн тэтгэлгийн шийдвэр өөрчлөгдөх тул яг хувийг шалгана. |
| 53 | Boundary | 2 | Тест дутуу | GPA 3.4 болон кредит 12 дээр шийдвэр өөрчлөгдөх тул зааг тест нэмнэ. |
| 54 | Zero | 1 | Тест дутуу | 50 хувийн оронд 0 буцаах тул assertEquals(50, ...) ашиглана. |
| 54 | Boundary | 1 | Тест дутуу | GPA 3.0 дээр тэтгэлэг 50 биш 0 болох тул зааг тест нэмнэ. |
| 54 | True, False | 2 | Тест дутуу | 50 хувийн тэтгэлгийн нөхцөл өөрчлөгдөх тул яг хувийг шалгана. |

### Ангиллын нэгтгэл

| Метод | Тест дутуу | Equivalent | Нийт |
|---|---:|---:|---:|
| letterGrade() | 19 | 0 | 19 |
| gpa() | 4 | 0 | 4 |
| scholarship() | 23 | 0 | 23 |
| Нийт | 46 | 0 | 46 |

### Ангиллын дүгнэлт

Амьд үлдсэн 46 мутантыг кодын зан төлөвт
үзүүлэх нөлөөгөөр нь шинжлэн тест дутуу гэж
ангилав. Equivalent гэж ангилах үндэслэлтэй
мутант одоогоор илрээгүй.

Үсгэн дүнгийн тестүүд зөвхөн null биш эсэхийг,
голч болон тэтгэлгийн тестүүд зөвхөн зөвшөөрөгдсөн
мужид байгаа эсэхийг шалгаж байсан нь олон
мутант амьд үлдэх үндсэн шалтгаан болсон.

B1 хэсэгт assertion-уудыг яг утгын шалгалт
болгож, B2 хэсэгт зааг утга болон дутуу
нөхцөлийн тестүүдийг нэмнэ. Ангиллыг дараагийн
PIT хэмжилтүүдээр баталгаажуулна.


## 3. Хэсэг B — Тестүүдийг хүчтэй болгох

### B1 — Assertion сайжруулах

Одоо байгаа 6 тестийн оролтыг өөрчлөхгүйгээр
assertNotNull болон assertTrue шалгалтуудыг
яг утгын assertEquals шалгалтаар сольсон.

Нийт 13 assertEquals шалгалттай болгож,
6 assertThrows шалгалтыг хэвээр хадгалсан.

| Үзүүлэлт | Starter | B1 |
|---|---:|---:|
| Line Coverage | 100% | 100% |
| Нийт мутант | 63 | 63 |
| Killed | 17 | 45 |
| Survived | 46 | 18 |
| Mutation Coverage | 27% | 71% |
| Test Strength | 27% | 71% |

PIT гаралт:

> Generated 63 mutations Killed 45 (71%)

Assertion-уудыг сайжруулснаар 28 нэмэлт
мутантыг устгаж, mutation coverage 44 нэгж
хувиар өссөн. Line coverage өөрчлөгдөөгүй
боловч тестийн алдаа илрүүлэх чадвар нэмэгдсэн.

B1-ийн дараа 13 boundary mutant болон
5 removed conditional mutant амьд үлдсэн.

Нотолгоо:

- [PIT B1 гаралт](results/pit-B1.txt)
- [JUnit B1 гаралт](results/mvn-test-B1.txt)


### B2 — Зааг утгын тестүүд нэмэх

B1-ийн дараа 18 мутант амьд үлдсэн.
Үүнээс 13 нь Conditional Boundary,
5 нь Remove Conditional ORDER_IF мутант байсан.
Эдгээрийг устгахын тулд 7 шинэ тест нэмсэн.

| Тестийн нэр | Шалгасан нөхцөл |
|---|---|
| letterGrade_boundaryValues | 0, 60, 70, 80, 90, 100 болон заагийн өмнөх утгууд |
| letterGrade_outsideBoundaries | -0.01, 100.01 хүчингүй оролт |
| gpa_allLetterGrades | A, B, C, D, F дүнгийн голч болон дундаж |
| scholarship_fullBoundary | GPA 3.8, 15 кредит болон заагийн өмнөх утгууд |
| scholarship_partialBoundary | GPA 3.4, 12 кредит болон заагийн өмнөх утгууд |
| scholarship_minimumBoundary | GPA 3.0, 2.99, 0.0, 4.0 болон 0 кредит |
| scholarship_inputBoundaries | Сөрөг GPA, 4-өөс их GPA, сөрөг кредит |

### B2 — PIT хэмжилтийн үр дүн

results/pit-B2.txt файлын бодит гаралт:

    Generated 63 mutations Killed 63 (100%)
    Mutations with no coverage 0. Test strength 100%

### Эхлэл → B1 → B2 харьцуулалт

| Үзүүлэлт | Эхлэл | B1 | B2 |
|---|---:|---:|---:|
| Тестийн метод | 6 | 6 | 13 |
| Нийт мутант | 63 | 63 | 63 |
| Killed | 17 | 45 | 63 |
| Survived | 46 | 18 | 0 |
| Mutation Score | 27% | 71% | 100% |
| Line Coverage | 100% | 100% | 100% |

B1 шатанд 28 нэмэлт мутант устгасан.
B2 шатанд үлдсэн 18 мутантыг бүрэн устгасан.
Mutation score 27 хувиас 100 хувь болж,
тоймлосон үзүүлэлтээр 73 нэгж хувиар өссөн.
85 хувийн шаардлагыг бүрэн хангасан.

### Эцсийн PIT тайлангийн зураг

![PIT B2 Mutation Coverage 100%](results/pit-B2.png)

### B2 хэмжилтийн нотолгоо

- [PIT Starter](results/pit-start.txt)
- [PIT B1](results/pit-B1.txt)
- [PIT B2](results/pit-B2.txt)
- [JaCoCo B2](results/jacoco-B2.csv)
- [Maven B2](results/mvn-verify-B2.txt)

### B2 — JaCoCo эцсийн үр дүн

| Үзүүлэлт | Хамрагдсан | Хувь |
|---|---:|---:|
| Instruction | 152/152 | 100% |
| Branch | 41/41 | 100% |
| Line | 25/25 | 100% |
| Complexity | 26/26 | 100% |
| Method | 4/4 | 100% |

Нийт 13 тест амжилттай ажилласан.
Failures: 0, Errors: 0, Skipped: 0.

Үндсэн код Starter хувилбараас
өөрчлөгдөөгүй болохыг git diff
командаар баталгаажуулсан.

## 4. Хэсэг C — Manual Mutation

Үндсэн кодын scholarship() методын
gpa >= 3.8 нөхцөлийг gpa > 3.8 болгон
зориудаар өөрчилсөн.

Анхны нөхцөл:

    if (gpa >= 3.8 && credits >= 15) return 100;

Мутант нөхцөл:

    if (gpa > 3.8 && credits >= 15) return 100;

Тестийн оролт:

- GPA: 3.8
- Credits: 15
- hasViolation: false

Тестийн бодит үр дүн:

    ScholarshipCalculatorTest.scholarship_fullBoundary:122
    expected: <100> but was: <70>
    Tests run: 13, Failures: 1, Errors: 0, Skipped: 0
    BUILD FAILURE

Зааг утгын тест нь нөхцөлийн өөрчлөлтийг
амжилттай илрүүлсэн тул мутант устсан.

Үндсэн кодыг git restore командаар сэргээж,
дахин тестлэхэд дараах үр дүн гарсан.

    Tests run: 13, Failures: 0, Errors: 0, Skipped: 0
    BUILD SUCCESS

Нотолгоо:

- [Manual mutant](results/mvn-test-manual-mutant.txt)
- [Restored test](results/mvn-test-restored.txt)

## 5. Equivalent Mutant

Анхны нөхцөл:

    credits < 0

Эквивалент мутант:

    credits <= -1

credits нь int төрөлтэй учраас дээрх хоёр
нөхцөл бүх боломжит бүхэл тоон оролтод
ижил үр дүн гаргана.

Иймээс ямар ч тестээр хоёр нөхцөлийг
ялгаж, мутантыг устгах боломжгүй.

Энэ нь онолын жишээ бөгөөд PIT-ийн
бодит хэмжилтээр амьд үлдсэн мутант биш.

Эцсийн PIT хэмжилтээр 63 мутантаас
63-ыг устгасан тул амьд үлдсэн мутант
байхгүй.

## 6. Дүгнэлт

Энэхүү лабораторийн ажлаар кодын хамралт болон мутацийн тестийн ялгааг судалсан.
Анхны line coverage 100 хувь байсан боловч mutation score 27 хувь байсан нь кодын мөрийг ажиллуулах төдийд тестийн чанар баталгаажихгүйг харуулсан.
Assertion-уудыг сайжруулснаар mutation score 71 хувьд хүрсэн.
Зааг утгын нэмэлт тестүүдийг бичсэнээр 63 мутантыг бүрэн устгаж, mutation score болон branch coverage 100 хувьд хүрсэн.
Manual mutation туршилтаар зааг утгын тест нөхцөлийн алдааг бодитоор илрүүлж байгааг баталгаажуулсан.
AI туслахыг тестийн тохиолдол боловсруулах, мутантын ангилал хийх болон алдаа засахад ашигласан.
AI-аар бичүүлсэн тест нь өндөр code coverage үзүүлсэн ч сул assertion, дутуу зааг утга, буруу хүлээгдэж буй үр дүн агуулж болзошгүй учраас mutation score-оор алдаа илрүүлэх бодит чадварыг нь шалгах шаардлагатай.
Иймээс AI-аар үүсгэсэн тестийг шууд найдвартай гэж үзэхгүйгээр JUnit, JaCoCo, PIT ашиглан баталгаажуулж, амьд үлдсэн мутантуудад үндэслэн сайжруулах нь зүйтэй гэж дүгнэсэн.
