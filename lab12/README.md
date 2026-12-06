# Лаборатори №12 — Загварт суурилсан тест ба мини Model Checker

## Оюутны мэдээлэл

- Нэр: Шийрэвнинж
- Оюутны код: B232270049
- Хичээл: F.CSA313

## Ажлын орчин

### Java
```text
openjdk version "21.0.13" 2026-10-20
OpenJDK Runtime Environment (build 21.0.13+9-1-deb13u2-Debian)
OpenJDK 64-Bit Server VM (build 21.0.13+9-1-deb13u2-Debian, mixed mode, sharing)
```

### Maven
```text
Apache Maven 3.9.9
Maven home: /usr/share/maven
Java version: 21.0.13, vendor: Debian, runtime: /usr/lib/jvm/java-21-openjdk-amd64
Default locale: en_US, platform encoding: UTF-8
OS name: "linux", version: "6.12.117+deb13-amd64", arch: "amd64", family: "unix"
```

## Хэсэг A — FSM загвар

### Төлөвийн диаграм

```mermaid
stateDiagram-v2
    direction LR

    [*] --> IDLE : new GumballMachine(n) [n > 0]
    [*] --> SOLD_OUT : new GumballMachine(n) [n == 0]

    IDLE --> READY : insertCoin / accept coin (true)
    IDLE --> IDLE : ejectCoin / ignore (false)
    IDLE --> IDLE : turnCrank / ignore (false)
    IDLE --> IDLE : refill(n) [n > 0] / add gumballs (true)

    READY --> READY : insertCoin / return extra coin (false)
    READY --> IDLE : ejectCoin / return coin (true)
    READY --> IDLE : turnCrank [gumballs > 1] / dispense (true)
    READY --> SOLD_OUT : turnCrank [gumballs == 1] / dispense (true)
    READY --> READY : refill(n) [n > 0] / add gumballs (true)

    SOLD_OUT --> SOLD_OUT : insertCoin / return coin (false)
    SOLD_OUT --> SOLD_OUT : ejectCoin / ignore (false)
    SOLD_OUT --> SOLD_OUT : turnCrank / ignore (false)
    SOLD_OUT --> IDLE : refill(n) [n > 0] / add gumballs (true)
```

### Төлөвүүдийн тайлбар

| Төлөв | Тайлбар |
|---|---|
| IDLE | Бохь байгаа, зоос оруулаагүй |
| READY | Зоос оруулсан, бохь авахад бэлэн |
| SOLD_OUT | Бохь дууссан |

### Шилжилтийн тоо

| Төлөв | Шилжилтийн тоо |
|---|---:|
| IDLE | 4 |
| READY | 5 |
| SOLD_OUT | 4 |
| Нийт | 13 |
| Эхлэлийн шилжилт | 2 |

refill(n <= 0) үйлдэл нь дурын төлөвт false буцааж,
машины төлөв болон талбаруудыг өөрчлөхгүй.

### Инвариантууд

- I1: gumballs >= 0
- I2: (state == SOLD_OUT) == (gumballs == 0)
- I3: hasCoin == (state == READY)


## Хэсэг B — Шилжилтийн 100% хамралттай тест

### Шилжилтийн хүснэгт

| № | Эх төлөв | Event | Guard | Очих төлөв | Тестийн нэр |
|---|---|---|---|---|---|
| 1 | Эхлэл | Constructor | n > 0 | IDLE | initialToIdle |
| 2 | Эхлэл | Constructor | n == 0 | SOLD_OUT | initialToSoldOut |
| 3 | IDLE | insertCoin | — | READY | idleInsertCoinToReady |
| 4 | IDLE | ejectCoin | — | IDLE | idleEjectCoinIgnored |
| 5 | IDLE | turnCrank | — | IDLE | idleTurnCrankIgnored |
| 6 | IDLE | refill | n > 0 | IDLE | idleRefillStaysIdle |
| 7 | READY | insertCoin | — | READY | readyInsertCoinIgnored |
| 8 | READY | ejectCoin | — | IDLE | readyEjectCoinToIdle |
| 9 | READY | turnCrank | gumballs > 1 | IDLE | readyTurnCrankToIdle |
| 10 | READY | turnCrank | gumballs == 1 | SOLD_OUT | readyTurnCrankToSoldOut |
| 11 | READY | refill | n > 0 | READY | readyRefillStaysReady |
| 12 | SOLD_OUT | insertCoin | — | SOLD_OUT | soldOutInsertCoinIgnored |
| 13 | SOLD_OUT | ejectCoin | — | SOLD_OUT | soldOutEjectCoinIgnored |
| 14 | SOLD_OUT | turnCrank | — | SOLD_OUT | soldOutTurnCrankIgnored |
| 15 | SOLD_OUT | refill | n > 0 | IDLE | soldOutRefillToIdle |
| 16 | Дурын төлөв | refill | n <= 0 | Өөрчлөлтгүй | invalidRefillIgnored |

### Хамралтын үр дүн

| Үзүүлэлт | Үр дүн |
|---|---:|
| Үндсэн шилжилт | 13/13 |
| Эхлэлийн шилжилт | 2/2 |
| Нэмэлт буруу оролтын тест | 1 |
| Шилжилтийн хамралт | 100% |
| Нийт тест | 16 |
| Амжилттай | 16 |
| Failures | 0 |
| Errors | 0 |
| Skipped | 0 |

### Maven тестийн гаралт

Ажиллуулсан команд:

```bash
mvn clean test 2>&1 | tee results/mvn-test-B.txt
```

Бодит үр дүн:

```text
[INFO] Tests run: 16, Failures: 0, Errors: 0, Skipped: 0
[INFO] BUILD SUCCESS
```

Бүтэн гаралт: [mvn-test-B.txt](results/mvn-test-B.txt)

### Юуг баталсан, юуг баталж чадаагүй вэ?

Бүх 13 үндсэн шилжилт болон эхлэлийн хоёр шилжилтийг
тусдаа тестээр шалгаж, сонгосон оролтуудад очих төлөв,
буцаах утга, бохины үлдэгдэл, гаргасан бохины тоо
спецификацитай тохирч байгааг баталгаажуулсан.
Гэвч шилжилтийн 100% хамралт нь бүх боломжит үйлдлийн
дараалал зөв ажиллах болон бүх инвариант үргэлж
биелэхийг батлахгүй.
Тухайлбал, hasCoin талбарыг энэ хэсгийн assert-уудаар
шалгаагүй тул I3 инвариантын зөрчил илрэхгүй үлдэх боломжтой.


## Хэсэг C — Mini Bounded Model Checker

### Хайлтын аргачлал

ExplorerTest.java нь insertCoin, ejectCoin, turnCrank,
refill(2) гэсэн дөрвөн event-ийн бүх боломжит дарааллыг
0-ээс 5 хүртэлх гүнд үүсгэж шалгана.

Эхний бохины тоог 0, 1, 3 гэсэн гурван утгаар сонгосон.
Дараалал бүрийг шинэ машин дээр ажиллуулж I1, I2, I3
инвариантуудыг шалгасан.

Гүнийг өсгөж хайх iterative deepening арга ашигласан тул
хамгийн эхэнд илэрсэн зөрчил нь хамгийн богино сөрөг
жишээ болно. Зөрчил илэрсэн ч хайлтыг зогсоогоогүй.

### Шалгасан дарааллын тооцоо

| Гүн | Дараалал | 3 эхлэлээр |
|---:|---:|---:|
| 0 | 1 | 3 |
| 1 | 4 | 12 |
| 2 | 16 | 48 |
| 3 | 64 | 192 |
| 4 | 256 | 768 |
| 5 | 1024 | 3072 |
| Нийт | 1365 | 4095 |

### Checker-ийн бодит гаралт

Ажиллуулсан команд:

```bash
mvn test -Dtest=ExplorerTest 2>&1 | tee results/checker-bug.txt
```

```text
=== BOUNDED MODEL CHECKER ===
Maximum depth: 5
Checked sequences: 4095
Violating sequences: 196
Shortest counterexample:
Initial gumballs: 1
Sequence: [insertCoin, turnCrank]
Depth: 2
Violated invariants: [I3]
State: SOLD_OUT
Gumballs: 0
Has coin: true
Dispensed: 1
```

| Үзүүлэлт | Үр дүн |
|---|---:|
| Шалгасан нийт дараалал | 4095 |
| Зөрчилтэй дараалал | 196 |
| Зөрчилгүй дараалал | 3899 |
| Хамгийн богино сөрөг жишээний гүн | 2 |
| JUnit Tests run | 1 |
| Failures | 1 |
| Errors | 0 |
| Skipped | 0 |

```text
expected: <0> but was: <196>
BUILD FAILURE
```

Бүтэн гаралт: [checker-bug.txt](results/checker-bug.txt)

### Хамгийн богино сөрөг жишээ

Эхний бохины тоо: 1.

| Алхам | Event | Төлөв | gumballs | hasCoin | dispensed |
|---:|---|---|---:|---|---:|
| 0 | Constructor | IDLE | 1 | false | 0 |
| 1 | insertCoin | READY | 1 | true | 0 |
| 2 | turnCrank | SOLD_OUT | 0 | true | 1 |

Сүүлийн бохийг гаргасны дараа машин SOLD_OUT төлөвт
шилжсэн боловч hasCoin талбар true хэвээр үлдсэн.
Ингэснээр hasCoin == (state == READY) гэсэн I3
инвариант зөрчигдсөн.

Гүн 0 болон 1-д зөрчил илрээгүй бөгөөд гүн 2-т анхны
зөрчил илэрсэн учраас уг дараалал хамгийн богино
сөрөг жишээ мөн.

### Хэсэг B-ийн тестүүд яагаад алдааг илрүүлээгүй вэ?

B хэсгийн readyTurnCrankToSoldOut тест нь ижил үйлдлийн
дарааллыг ажиллуулсан боловч зөвхөн очих төлөв,
буцаах утга, бохины үлдэгдэл болон гаргасан бохины
тоог шалгасан.

hasCoin талбарыг assert хийгээгүй учраас I3 инвариантын
зөрчил илрээгүй. Иймээс шилжилтийн 100% хамралттай,
бүх тест амжилттай байсан ч машины дотоод төлөвийн
зөрчил үлдэж болохыг checker харуулсан.


## Хэсэг D — Регресс тест ба алдаа засвар

### D1 — Регресс тест (RED)

Model Checker-ийн илрүүлсэн хамгийн богино сөрөг
жишээнд үндэслэн regressionLastGumballClearsCoin
нэртэй тусдаа JUnit тест нэмсэн.

Эхний бохины тоо: 1.

Үйлдлийн дараалал:

1. insertCoin()
2. turnCrank()

Тест нь машины төлөв SOLD_OUT, бохины үлдэгдэл 0,
гаргасан бохины тоо 1, hasCoin false байхыг шалгана.

Ажиллуулсан команд:

```bash
mvn test -Dtest=GumballMachineTest 2>&1 | tee results/mvn-test-regression-red.txt
```

Бодит үр дүн:

```text
Last gumball must clear the coin ==> expected: <false> but was: <true>
Tests run: 17, Failures: 1, Errors: 0, Skipped: 0
BUILD FAILURE
```

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 17 |
| Амжилттай | 16 |
| Failures | 1 |
| Errors | 0 |
| Skipped | 0 |

Бүтэн гаралт:
[mvn-test-regression-red.txt](results/mvn-test-regression-red.txt)

Регресс тест нь Model Checker-ийн илрүүлсэн I3
инвариантын зөрчлийг хамгийн богино үйлдлийн
дарааллаар дахин илрүүлсэн.

Энэ шатанд үндсэн кодыг өөрчлөөгүй бөгөөд алдаа
засахаас өмнөх RED төлөвийг тусдаа commit-оор
хадгалсан.


## Хэсэг D — Регресс тест ба алдаа засвар

### D1 — Регресс тест (RED)

Model Checker-ийн илрүүлсэн хамгийн богино сөрөг
жишээнд үндэслэн regressionLastGumballClearsCoin
нэртэй тусдаа JUnit тест нэмсэн.

Эхний бохины тоо: 1.

Үйлдлийн дараалал:

1. insertCoin()
2. turnCrank()

Тест нь машины төлөв SOLD_OUT, бохины үлдэгдэл 0,
гаргасан бохины тоо 1, hasCoin false байхыг шалгана.

Ажиллуулсан команд:

```bash
mvn test -Dtest=GumballMachineTest 2>&1 | tee results/mvn-test-regression-red.txt
```

Бодит үр дүн:

```text
Last gumball must clear the coin ==> expected: <false> but was: <true>
Tests run: 17, Failures: 1, Errors: 0, Skipped: 0
BUILD FAILURE
```

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 17 |
| Амжилттай | 16 |
| Failures | 1 |
| Errors | 0 |
| Skipped | 0 |

Бүтэн гаралт:
[mvn-test-regression-red.txt](results/mvn-test-regression-red.txt)

Регресс тест нь Model Checker-ийн илрүүлсэн I3
инвариантын зөрчлийг хамгийн богино үйлдлийн
дарааллаар дахин илрүүлсэн.

Энэ шатанд үндсэн кодыг өөрчлөөгүй бөгөөд алдаа
засахаас өмнөх RED төлөвийг тусдаа commit-оор
хадгалсан.


### D2 — Үндсэн кодын алдаа засвар (GREEN)

#### Алдааны шалтгаан

GumballMachine.java файлын turnCrank() методод
сүүлийн бохийг гаргасны дараа SOLD_OUT төлөвт
шилжих үед hasCoin талбарыг false болгоогүй байсан.

Ингэснээр SOLD_OUT төлөвт hasCoin == true болж,
I3 инвариант зөрчигдөж байсан.

#### Кодын өөрчлөлт

```diff
             hasCoin = false;
             state = State.IDLE;
         } else {
+            hasCoin = false;
             state = State.SOLD_OUT;
         }
         return true;
```

Үндсэн кодод зөвхөн нэг мөр нэмсэн бөгөөд бусад
метод болон шилжилтийн логикийг өөрчлөөгүй.

#### Model Checker-ийн дахин хэмжилт

Ажиллуулсан команд:

```bash
mvn test -Dtest=ExplorerTest 2>&1 | tee results/checker-clean.txt
```

Бодит үр дүн:

```text
=== BOUNDED MODEL CHECKER ===
Maximum depth: 5
Checked sequences: 4095
Violating sequences: 0
No invariant violations found.
```

Бүтэн гаралт: [checker-clean.txt](results/checker-clean.txt)

#### Бүх тестийн эцсийн хэмжилт

Ажиллуулсан команд:

```bash
mvn clean test 2>&1 | tee results/mvn-test-final.txt
```

Бодит үр дүн:

```text
Tests run: 18, Failures: 0, Errors: 0, Skipped: 0
BUILD SUCCESS
```

| Тестийн төрөл | Нийт | Амжилттай |
|---|---:|---:|
| Шилжилтийн болон нэмэлт оролтын тест | 16 | 16 |
| Регресс тест | 1 | 1 |
| Model Checker | 1 | 1 |
| Нийт | 18 | 18 |

Бүтэн гаралт: [mvn-test-final.txt](results/mvn-test-final.txt)

### RED → GREEN харьцуулалт

| Үзүүлэлт | Засварын өмнө | Засварын дараа |
|---|---:|---:|
| Шалгасан дараалал | 4095 | 4095 |
| Зөрчилтэй дараалал | 196 | 0 |
| Зөрчилгүй дараалал | 3899 | 4095 |
| Регресс тест | FAIL | PASS |
| Model Checker | FAIL | PASS |
| Maven build | FAILURE | SUCCESS |

Хамгийн богино сөрөг жишээ болох initial=1,
[insertCoin, turnCrank] дараалал засварын дараа
I3 инвариантыг зөрчихөө больсон.

### Bounded Model Checker-ийн хязгаарлалт

Checker нь зөвхөн 0-5 хүртэлх урттай дараалал,
0, 1, 3 гэсэн эхлэлийн утгууд болон дөрвөн
сонгосон event-ийг шалгасан.
Иймээс 4095 дараалалд зөрчил илрээгүй нь
хязгааргүй урттай дараалал болон бусад бүх
оролтод систем зөв ажиллахыг бүрэн батлахгүй.
Хайлтын гүн нэмэгдэхэд шалгах дарааллын тоо
экспоненциал хурдаар өснө.

## Нэгдсэн хэмжилтийн үр дүн

| Үе шат | Тестийн тоо | Failures | Шалгасан дараалал | Зөрчил | Build |
|---|---:|---:|---:|---:|---|
| B — Transition tests | 16 | 0 | - | - | SUCCESS |
| C — Model Checker | 1 | 1 | 4095 | 196 | FAILURE |
| D1 — Regression RED | 17 | 1 | - | - | FAILURE |
| D2 — Checker GREEN | 1 | 0 | 4095 | 0 | SUCCESS |
| D2 — Final tests | 18 | 0 | 4095 | 0 | SUCCESS |

## Дүгнэлт

Энэхүү лабораторийн ажлаар GumballMachine системийг
төгсгөлөг төлөвийн машинаар загварчилж, үндсэн 13
шилжилт болон эхлэлийн хоёр шилжилтийг тестээр хамруулсан.
Model-based testing нь загварт тодорхойлсон төлөв,
үйлдэл, шилжилтийн зөв ажиллагааг шалгадаг.
Гэвч шилжилтийн 100% хамралттай 16 тест амжилттай
байсан ч hasCoin талбарын I3 инвариантын зөрчил
илрээгүй.
Invariant checking ашиглан 4095 үйлдлийн дарааллыг
шалгахад 196 зөрчилтэй дараалал болон хамгийн богино
[insertCoin, turnCrank] сөрөг жишээг илрүүлсэн.
Уг сөрөг жишээг регресс тест болгон хадгалж, үндсэн
кодод нэг мөр нэмснээр алдааг зассан.
Засварын дараа 4095 дараалалд зөрчил илрээгүй бөгөөд
нийт 18 тест амжилттай ажилласан.
Bounded Model Checker нь сонгосон хязгаарын дотор
системийг шалгадаг бол TLA+ болон TLC ашиглан
системийн төлөв, шилжилт, инвариантыг формаль
загварчилж, илүү өргөн төлөвийн орон зайг системтэй
шинжлэх боломжтой.
Иймээс model-based testing, invariant checking болон
регресс тестийг хослуулан ашиглах нь программын
чанар, найдвартай байдлыг сайжруулах ач холбогдолтой.

