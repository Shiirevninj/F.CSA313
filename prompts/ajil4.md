# Ажил 4 — Synthetic өгөгдөл

- AI туслах: Claude (Anthropic)
- Загвар: sonner 5.5
- Огноо: 2026-12-17

## Prompt 1

Программ хангамжийн автомат тестэд ашиглах 20 мөр зохиомол хэрэглэгчийн өгөгдлийг CSV форматаар үүсгэ.

Баганын нэр болон дараалал:

name,email,age,country,role

Өгөгдөл нь PII агуулаагүй, бодит мэт боловч бүрэн зохиомол байх ёстой. Бодит хүний хувийн мэдээлэл ашиглахгүй.

Толгой мөрийг оруулна. Толгой мөрөөс гадна яг 20 хэрэглэгчийн өгөгдөл үүсгэнэ.

Зөвхөн CSV өгөгдөл гарга. Нэмэлт тайлбар бичихгүй.

## AI-ийн хариулт

Чатаас хуулсан Markdown холбоос болон мөрийн
форматлалтыг арилгасан. Өгөгдлийн утгыг өөрчлөөгүй.

```csv
name,email,age,country,role
Бат-Эрдэнэ Ганбат,bat.test01@example.com,28,Mongolia,admin
Сарангэрэл Доржсүрэн,sarangerel.test02@example.com,34,Mongolia,editor
Anna Kowalski,anna.test03@example.org,41,Poland,viewer
Lucas Moreau,lucas.test04@example.net,25,France,developer
Aiko Tanaka,aiko.test05@example.com,30,Japan,editor
Omar Haddad,omar.test06@example.org,37,Jordan,admin
Sofia Lindqvist,sofia.test07@example.net,29,Sweden,viewer
Mateo Fernández,mateo.test08@example.com,45,Spain,manager
Priya Nair,priya.test09@example.org,32,India,developer
Төгөлдөр Баярсайхан,tuguldur.test10@example.net,23,Mongolia,viewer
Emily Carter,emily.test11@example.com,38,United States,manager
Klaus Brandt,klaus.test12@example.org,52,Germany,admin
Min-jun Park,minjun.test13@example.net,27,South Korea,developer
Chiara Romano,chiara.test14@example.com,35,Italy,editor
Thabo Nkosi,thabo.test15@example.org,31,South Africa,viewer
Oyunchimeg Tseveen,oyunchimeg.test16@example.net,26,Mongolia,developer
Liam O'Brien,liam.test17@example.com,43,Ireland,manager
Isabela Santos,isabela.test18@example.org,29,Brazil,editor
Wei Zhang,wei.test19@example.net,36,China,viewer
Nurlan Abenov,nurlan.test20@example.com,33,Kazakhstan,developer
```
