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

