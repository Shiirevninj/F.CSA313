# Ажил 3 — AI Self-healing locator

- AI туслах: Claude (Anthropic)
- Загвар: ашигласан загварын нэр
- Огноо: 2026-12-17

## Prompt
Та Playwright автомат тестийн мэргэжилтэн.

Вэб хуудасны HTML бүтэц өөрчлөгдсөний улмаас өмнө нь амжилттай ажиллаж байсан автомат тест унасан.

**Анхны HTML (V1):**

```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v1</title></head>
<body>
  <h1>Нэвтрэх</h1>
  <form>
    <input id="email" type="email" placeholder="И-мэйл">
    <input id="password" type="password" placeholder="Нууц үг">
    <button id="loginBtn" type="submit">Нэвтрэх</button>
  </form>
</body>
</html>
```

**Шинэчилсэн HTML (V2):**

```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```

**Анхны Playwright тест:**

```typescript
test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});
```

**Бодит алдааны мэдээлэл:**

```text
TimeoutError: locator.click: Timeout 10000ms exceeded.
Call log:
  - waiting for locator('#loginBtn')
```

Дараах даалгаврыг гүйцэтгэнэ үү.

1. Тест амжилтгүй болсон шалтгааныг тайлбарла.
2. Шинэ HTML бүтэц дээр ажиллах locator санал болго.
3. AI-ийн санал болгосон locator ашигласан Playwright TypeScript тест бич.
4. Санал болгосон locator-ийн давуу болон сул талыг тайлбарла.
5. Анхны тестийг устгахгүй, HTML файлуудыг өөрчлөхгүй.
6. Байхгүй элемент, баталгаажаагүй функциональ шаардлага зохиохгүй.

Одоо байгаа DEMO болон pageUrl хувьсагчийг ашиглана. Хариултыг Монгол хэлээр өг.
## AI хариулт
1. Тест унасан шалтгаан

Анхны тест #loginBtn гэсэн id-д суурилсан locator ашигласан. V2 хувилбарт товчны HTML нь ингэж өөрчлөгдсөн:

V1: <button id="loginBtn" type="submit">Нэвтрэх</button>
V2: <button class="btn btn-primary" type="submit">Нэвтрэх</button>

id="loginBtn" атрибут V2-оос бүрмөсөн хасагдсан. Тиймээс #loginBtn ямар ч элементтэй таарахгүй, Playwright 10 секунд хүртэл элемент гарч ирэхийг хүлээгээд TimeoutError үүсгэсэн. Товч өөрөө алга болоогүй, текст (Нэвтрэх), төрөл (type="submit") хэвээр байна. Тест нь хэрэглэгчид харагддаг шинж чанар биш, хэрэгжилтийн нэг дотоод атрибутаас хэт хамааралтай байсан.

2. Санал болгох locator

Үндсэн санал: role + нэрээр хайх locator

ts
page.getByRole('button', { name: 'Нэвтрэх' })

V2 хуудсанд button role-той элемент ганцхан байгаа (Нэвтрэх товч), мөн h1 нь "Тавтай морил" болсон тул нэр давхцахгүй.

Нөөц сонголт (шаардлагатай бол): page.locator('form.auth-form button[type="submit"]')

3. Playwright TypeScript тест

Анхны тест хэвээр үлдэнэ, доорх нь шинээр нэмэх тест:

ts
// Анхны тест (өөрчлөөгүй, V2 дээр унана гэж хүлээгдэж буй)
test(`id локатор — ${DEMO}`, async ({ page }) => {
await page.goto(pageUrl(DEMO));
await page.locator('#loginBtn').click();
});

// Шинэ тест: role + нэрээр хайх locator
test(`role локатор — ${DEMO}`, async ({ page }) => {
await page.goto(pageUrl(DEMO));
await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});

Би зөвхөн товч дээр дарах алхмыг хадгалсан. Нэвтэрсний дараах үр дүнгийн талаар expect нэмээгүй, учир нь тэр талаар өгөгдсөн мэдээлэл байхгүй.

4. Давуу ба сул тал

Давуу тал

Хэрэглэгчийн өнцгөөс ойр: хэрэглэгч товчийг "товч" гэж, "Нэвтрэх" гэсэн бичгээр таньдаг. Тест ч яг ийм байдлаар хайна.
Дизайн өөрчлөлтөд тэсвэртэй: CSS класс (btn btn-primary), id, DOM-ийн давхарга (div.field, main) өөрчлөгдсөн ч тест ажиллана.
Хандалтын шалгалт болно: элемент зөв button role-той, нэртэй байх тохиолдолд л олдоно.
Уншигдахад хялбар, автомат хүлээлт (auto-wait) болон actionability шалгалттай.

Сул тал

Текстээс хамаарна: товчны бичиг "Нэвтрэх"-ээс "Орох" болбол тест унана.
Олон хэл: хуудас хэл солих боломжтой бол нэр өөрчлөгдөж, тест унаж болно. Энэ тохиолдолд exact: true эсвэл тогтвортой data-testid илүү тохиромжтой.
Давхцах эрсдэл: хэрэв хожим нэг хуудсанд "Нэвтрэх" нэртэй хоёр товч (жишээ нь Google-ээр нэвтрэх) нэмэгдвэл strict mode алдаа гарна. Тэр үед page.locator('form.auth-form').getByRole(...) гэж хүрээг нарийсгана.
Нөөц сонголтын (CSS) сул тал: form.auth-form класс нь дизайны өөрчлөлтөд мэдрэмтгий.

Урт хугацааны зөвлөмж: хөгжүүлэгчтэй тохиролцож data-testid="login-submit" мэт тусгай атрибут нэмүүлбэл хамгийн тогтвортой болно. Одоогийн V2 HTML-д ийм атрибут байхгүй тул би үүнийг ашиглаагүй, HTML файлд ч өөрчлөлт оруулаагүй.
