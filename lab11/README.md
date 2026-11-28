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
[1mApache Maven 3.9.9[m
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

