"""Збирає три сторінки з одного каркаса. Запуск: python tools/build_demos.py
Тексти й приклади товарів міняйте тут, потім запустіть ще раз."""
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent / "demos"

PAGE = """<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{name}: демо-вітрина (концепт)</title>
<meta name="description" content="Концепт сайту, не офіційна сторінка закладу. Замовлення та оплати не проводяться.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23{ico}'/%3E%3Ccircle cx='16' cy='16' r='7' fill='%23{ico2}'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;700&family=Unbounded:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../_shared/demo.css">
<style>
:root {{ --c1: {c1}; --c2: {c2}; --accent: {accent}; }}
{css}</style>
</head>
<body id="top">
<div class="head">
  <div class="notice">Демо-вітрина / концепт — замовлення та оплати не проводяться</div>
  <nav><div class="wrap">
    <a class="logo" href="#top">{name}</a>
    <a class="opt" href="#catalog">Каталог</a>
    {nav}
    <a class="opt" href="#steps">Як працюємо</a>
    <a class="btn" href="#request">{cta}</a>
  </div></nav>
</div>

<header class="hero"><div class="wrap">
  <div class="hero-text">
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    <div class="row"><a class="btn" href="#request">{cta}</a><a class="btn line" href="#catalog">Дивитися каталог</a></div>
    <dl class="facts">
      <div><dt>Адреса</dt><dd>{addr}</dd></div>
      <div><dt>Оцінка в Google станом на 29.12.2026</dt><dd>5.0</dd></div>
    </dl>
  </div>
  <img src="assets/{hero}.svg" alt="{hero_alt}" width="600" height="480" onerror="this.onerror=null;this.src='assets/fallback.svg'">
</div></header>

<main>
<noscript><div class="wrap sec"><p class="lead">Каталог і форма працюють з увімкненим JavaScript.</p></div></noscript>
{main}
<section class="wrap sec" id="steps">
  <div class="sec-head"><h2>Як працюємо</h2><p class="lead">Так виглядав би шлях клієнта на справжньому сайті.</p></div>
  <ol class="steps">{steps}</ol>
</section>

<section class="white sec" id="place"><div class="wrap">
  <div class="sec-head"><h2>Де знайти</h2><p class="lead">{addr}. Графік роботи й контакти додасть власник.</p></div>
  <a class="btn line" href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener">Відкрити на карті</a>
</div></section>
</main>

<footer><div class="wrap">
  <h2>Це концепт, а не офіційний сайт</h2>
  <p>Сторінку зробив Влад, NEMO Studio, щоб показати, яким може бути сайт закладу. Товари, ціни, умови й малюнки тут лише для прикладу. Якщо ви власник і не хочете її тут бачити, напишіть, і ми видалимо на перше прохання.</p>
  <div class="row"><a class="btn" href="https://t.me/NEMO_Frag" target="_blank" rel="noopener">Написати @NEMO_Frag</a><a class="btn line" href="../../#sites">Інші демо</a></div>
</div></footer>
<script src="../_shared/demo.js"></script>
<script>
{js}
</script>
</body>
</html>
"""

FORM = """
<section class="{cls}sec" id="request"><div class="wrap">
  <div class="sec-head"><h2>{h}</h2><p class="lead">{p} Це демо, тож не вводьте справжні особисті дані.</p></div>
  <div class="grid2">
    <form id="brief">{fields}</form>
    <div class="preview">
      {extra}<div class="msg" id="out"></div>
      <div class="row"><a class="btn" id="send" href="https://t.me/NEMO_Frag" target="_blank" rel="noopener">Відкрити в Telegram</a><button type="button" class="btn line" id="copy">Скопіювати</button></div>
      <p class="status" id="st" role="status"></p>
    </div>
  </div>
</div></section>
"""


def steps(*xs):
    return "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in xs)


def build(slug, **k):
    k.setdefault("css", "")
    k["q"] = quote(k.pop("maps"))
    (ROOT / slug / "index.html").write_text(PAGE.format(**k), encoding="utf-8", newline="\n")


# ================================================================ example dudich
build(
    "example-dudich", name="example dudich", c1="#14211d", c2="#f3efe2", accent="#e9b949", ico="14211d", ico2="e9b949",
    addr="вул. Щирецька, 36, Львів", maps="вул. Щирецька, 36, Львів", cta="Скласти заявку",
    h1="Прикраси й ремонт, які <mark>легко обрати</mark> ще до візиту",
    lead="Концепт сайту для ювеліра: каталог з фільтрами, приклад «до і після» та заявка, з якої одразу зрозуміло, що потрібно.",
    hero="ring-halo", hero_alt="Малюнок: срібляста каблучка із синім каменем",
    nav='<a class="opt" href="#compare">До / Після</a>',
    css=""".cmp { position: relative; max-width: 760px; border-radius: 28px; overflow: hidden; background: var(--c1); }
.cmp img { width: 100%; height: auto; }
.cmp .top { position: absolute; inset: 0; clip-path: inset(0 calc(100% - var(--x, 50%)) 0 0); }
.cmp::after { content: ""; position: absolute; top: 0; bottom: 0; left: var(--x, 50%); width: 3px; margin-left: -1.5px; background: #fff; pointer-events: none; }
.cmp b { position: absolute; top: 16px; padding: 3px 12px; border-radius: 9px; background: #fff; color: var(--ink); font-size: 15px; }
.cmp b:first-of-type { left: 16px; } .cmp b:last-of-type { right: 16px; }
.range { display: block; width: 100%; max-width: 760px; min-height: 44px; margin-top: 10px; accent-color: var(--green); }
.picked { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 14px; padding: 12px 16px; border-radius: 14px; background: var(--bg); }
.picked button { min-height: 40px; border: 0; background: none; color: var(--green); font-weight: 700; text-decoration: underline; }
""",
    main="""
<section class="wrap sec" id="catalog">
  <div class="sec-head"><h2>Каталог</h2><p class="lead">Вироби, матеріали й ціни вигадані для прикладу. Замість малюнків будуть фото справжніх робіт.</p></div>
  <div class="filter" id="f" role="group" aria-label="Тип виробу"></div>
  <p class="count" id="count" role="status"></p>
  <div class="cards" id="cards"></div>
</section>

<section class="white sec" id="compare"><div class="wrap">
  <div class="sec-head"><h2>До / Після</h2><p class="lead">Потягніть повзунок. Це малюнок для прикладу, а не робота майстерні: сюди стануть справжні фото чистки й реставрації.</p></div>
  <div class="cmp" id="cmp">
    <img src="assets/after.svg" alt="Малюнок: каблучка після чистки, метал блищить" width="600" height="480" onerror="this.onerror=null;this.src='assets/fallback.svg'">
    <img class="top" src="assets/before.svg" alt="Малюнок: та сама каблучка до чистки, метал потьмянів" width="600" height="480" onerror="this.onerror=null;this.src='assets/fallback.svg'">
    <b>До</b><b>Після</b>
  </div>
  <input class="range" id="x" type="range" min="0" max="100" value="50" aria-label="Порівняти до і після">
</div></section>

<section class="wrap sec" id="trust">
  <div class="sec-head"><h2>Чому довіряють</h2><p class="lead">Оцінка 5.0 у Google станом на 29.12.2026. Решту цього блоку заповнить власник справжніми даними.</p></div>
  <div class="three">
    <div><h3>Матеріали</h3><p>Місце для інформації про проби металу й походження каменів.</p></div>
    <div><h3>Гарантія</h3><p>Місце для умов: на що вона діє і як довго.</p></div>
    <div><h3>Майстер</h3><p>Місце для фото майстра, досвіду та справжніх робіт.</p></div>
  </div>
</section>
""" + FORM.format(cls="white ", h="Складіть заявку", p="Оберіть потрібне, а сторінка збере текст для Telegram.", extra="", fields="""
      <div class="picked field" id="picked" hidden><span id="pname"></span><button type="button" id="unpick">Прибрати</button></div>
      <fieldset><legend>Що потрібно?</legend><div class="chips" id="type"></div></fieldset>
      <fieldset><legend>Який метал?</legend><div class="chips" id="metal"></div></fieldset>
      <fieldset><legend>Орієнтовний бюджет</legend><div class="chips" id="budget"></div></fieldset>
      <label class="lbl" for="note">Деталі</label>
      <textarea id="note" name="note" maxlength="600" placeholder="Наприклад: розмір 17, хочу зменшити на пів розміру"></textarea>"""),
    steps=steps(("Заявка", "Клієнт обирає виріб або описує поломку."), ("Оцінка", "Майстер відповідає з ціною та строком."),
                ("Робота", "Клієнт приносить виріб або погоджує ескіз."), ("Готово", "Клієнт забирає прикрасу в майстерні.")),
    js="""const ITEMS = [ // приклади, не справжні товари
  ['Каблучки', 'ring-solitaire', 'Каблучка з одним каменем', 'жовте золото', 'прозорий камінь', 18500],
  ['Каблучки', 'ring-halo', 'Каблучка із синім каменем', 'біле золото', 'синій камінь і дрібна обсипка', 24900],
  ['Каблучки', 'rings-pair', 'Пара обручок', 'рожеве золото', 'три дрібні камені в одній', 21000],
  ['Сережки', 'earrings-emerald', 'Сережки-краплі', 'жовте золото', 'зелений камінь', 16800],
  ['Сережки', 'earrings-pearl', 'Сережки з перлами', 'рожеве золото', 'перли', 9400],
  ['Підвіски', 'pendant-leaf', 'Підвіска з гілочкою', 'жовте золото', 'без вставки, гравіювання', 8200],
  ['Підвіски', 'pendant-ruby', 'Підвіска з червоним каменем', 'срібло', 'червоний камінь і обсипка', 5600],
  ['Ремонт', 'repair-size', 'Зміна розміру каблучки', 'золото або срібло', 'за потреби перевірка кріплень', 600],
  ['Ремонт', 'repair-stone', 'Закріплення каменя', 'золото або срібло', 'ваш камінь або підбір', 750],
  ['Ремонт', 'repair-chain', 'Ремонт ланцюжка', 'золото або срібло', 'без вставки', 400],
];
const ONE = { 'Каблучки': 'Каблучка', 'Сережки': 'Сережки', 'Підвіски': 'Підвіска', 'Ремонт': 'Ремонт' };
let picked = null;
function show(cat) {
  const list = ITEMS.filter(i => cat === 'Усі' || i[0] === cat);
  $('count').textContent = 'Показано прикладів: ' + list.length;
  $('cards').replaceChildren(...list.map(i => el('article', { className: 'card' }, pic(i[1], 'Малюнок: ' + i[2].toLowerCase()),
    el('div', { className: 'in' }, el('h3', { textContent: i[2] }), rows([['Метал', i[3]], [i[0] === 'Ремонт' ? 'Деталі' : 'Вставка', i[4]]]),
      el('p', { className: 'price' }, el('small', { textContent: 'Приклад ціни' }), 'від ' + money(i[5])),
      el('button', { type: 'button', className: 'btn', textContent: 'Запитати', ariaLabel: 'Запитати: ' + i[2], onclick() {
        picked = i[2]; document.querySelector(`[name=type][value="${ONE[i[0]]}"]`).checked = true; upd(); toForm(); } })))));
}
filter($('f'), ['Усі', 'Каблучки', 'Сережки', 'Підвіски', 'Ремонт'].map(x => [x, x]), show); show('Усі');
$('x').oninput = e => $('cmp').style.setProperty('--x', e.target.value + '%');
chips($('type'), 'type', ['Каблучка', 'Сережки', 'Підвіска', 'Ремонт', 'Інше']);
chips($('metal'), 'metal', ['Жовте золото', 'Біле золото', 'Рожеве золото', 'Срібло', 'Ще не знаю']);
chips($('budget'), 'budget', ['до 5 000 грн', '5 000–15 000 грн', '15 000+ грн', 'Порадьте']);
const upd = brief('example dudich', () => {
  const f = new FormData($('brief')), lines = [], missing = [];
  $('picked').hidden = !picked; $('pname').textContent = picked ? 'Обрано: ' + picked : '';
  if (picked) lines.push('Зацікавило: ' + picked);
  for (const [k, l, m] of [['type', 'Потрібно', 'що потрібно'], ['metal', 'Метал', 'метал'], ['budget', 'Бюджет', 'бюджет'], ['note', 'Деталі', 'деталі']]) {
    const v = (f.get(k) || '').trim(); v ? lines.push(l + ': ' + v) : missing.push(m);
  }
  return { lines, missing };
});
$('unpick').onclick = () => { picked = null; upd(); };""")

# ================================================================ example mirabell
build(
    "example-mirabell", name="example mirabell", c1="#3b1830", c2="#fdf0f3", accent="#f6b7c6", ico="3b1830", ico2="f6b7c6",
    addr="вул. Івана Виговського, 100, Львів", maps="вул. Івана Виговського, 100, Львів", cta="Замовити букет",
    h1="Букет під <mark>привід і бюджет</mark> за хвилину",
    lead="Концепт сайту для магазину квітів: два фільтри замість довгого листування і форма, що збирає все потрібне для доставки.",
    hero="peonies", hero_alt="Малюнок: букет рожевих півоній",
    nav='<a class="opt" href="#care">Догляд і доставка</a>',
    main="""
<section class="wrap sec" id="catalog">
  <div class="sec-head"><h2>Підберіть букет</h2><p class="lead">Букети, склад і ціни вигадані для прикладу. Замість малюнків будуть фото справжніх букетів.</p></div>
  <div class="filter" id="f1" role="group" aria-label="Привід"><b>Привід</b></div>
  <div class="filter" id="f2" role="group" aria-label="Бюджет"><b>Бюджет</b></div>
  <p class="count" id="count" role="status"></p>
  <div class="cards" id="cards"></div>
</section>

<section class="white sec" id="care"><div class="wrap">
  <div class="sec-head"><h2>Склад, догляд і доставка</h2></div>
  <div class="three">
    <div><h3>Склад</h3><p>Склад вказано в кожній картці. Якщо якоїсь квітки немає, флорист пропонує заміну до оплати. Це приклад правила, його підтвердить власник.</p></div>
    <div><h3>Догляд</h3><ul><li>Підріжте стебла навскоси</li><li>Приберіть листя, що торкається води</li><li>Міняйте воду щодня або через день</li><li>Тримайте далі від сонця й батарей</li></ul></div>
    <div><h3>Доставка й самовивіз</h3><p>Приклад умов: доставка по Львову у вибраний проміжок часу, самовивіз з вул. Івана Виговського, 100. Справжню вартість і години вкаже власник.</p></div>
  </div>
</div></section>
""" + FORM.format(cls="", h="Замовлення букета", p="Заповніть поля, і повідомлення для Telegram складеться саме.", extra="", fields="""
      <div class="field"><label class="lbl" for="item">Букет</label><select class="inp" id="item" name="item"><option value="">Порадьте мені</option></select></div>
      <div class="pair">
        <div class="field"><label class="lbl" for="date">Дата</label><input class="inp" id="date" name="date" type="date"></div>
        <div class="field"><label class="lbl" for="slot">Час</label><select class="inp" id="slot" name="slot"><option value="">Оберіть час</option><option>09:00–12:00</option><option>12:00–15:00</option><option>15:00–18:00</option><option>18:00–21:00</option></select></div>
      </div>
      <fieldset><legend>Як отримати?</legend><div class="chips" id="way"></div></fieldset>
      <div class="field" id="addrbox"><label class="lbl" for="addr">Адреса доставки</label><input class="inp" id="addr" name="addr" maxlength="160" autocomplete="off" placeholder="Вулиця, будинок"></div>
      <label class="lbl" for="card">Текст у листівку</label>
      <textarea id="card" name="card" maxlength="200" placeholder="Наприклад: З днем народження!"></textarea>
      <p class="sub" id="left"></p>"""),
    steps=steps(("Вибір", "Клієнт фільтрує букети за приводом і бюджетом."), ("Замовлення", "Вказує дату, час і текст у листівку."),
                ("Підтвердження", "Флорист відповідає і погоджує деталі."), ("Букет", "Кур'єр привозить або клієнт забирає сам.")),
    js="""const D = 'День народження', P = 'Побачення', V = 'Весілля', T = 'Подяка';
const ITEMS = [ // приклади, не справжні товари
  ['tulips', 'Сонячні тюльпани', 'жовті й коралові тюльпани, зелень', 950, [D, P, T]],
  ['daisies', 'Ромашковий ранок', 'ромашки, жовті сухоцвіти, евкаліпт', 780, [T, P, D]],
  ['field', 'Польовий', 'ромашки, тюльпани, сині ягоди, зелень', 1450, [V, T, D]],
  ['blush', 'Ніжний рожевий', 'троянди, півонії, ромашки, евкаліпт', 1900, [P, D, T]],
  ['white', 'Білий для нареченої', 'білі троянди й півонії, евкаліпт', 2600, [V]],
  ['box-berry', 'Ягідна коробка', 'півонії, троянди, темні ягоди', 2800, [D, T]],
  ['roses-red', 'Червоні троянди', 'троянди трьох відтінків червоного, зелень', 3200, [P, D]],
  ['peonies', 'Хмара півоній', 'рожеві й кремові півонії, зелень', 3400, [V, P, D]],
  ['box-warm', 'Тепла коробка', 'персикові троянди, півонії, ягоди', 3600, [T, D]],
];
const BUD = { all: () => true, low: p => p < 1500, mid: p => p >= 1500 && p <= 3000, high: p => p > 3000 };
let occ = 'all', bud = 'all';
function show() {
  const list = ITEMS.filter(i => (occ === 'all' || i[4].includes(occ)) && BUD[bud](i[3]));
  $('count').textContent = list.length ? 'Показано прикладів: ' + list.length : 'Для такого поєднання прикладів немає. Змініть привід або бюджет.';
  $('cards').replaceChildren(...list.map(i => el('article', { className: 'card' }, pic(i[0], 'Малюнок: букет «' + i[1] + '»'),
    el('div', { className: 'in' }, el('h3', { textContent: i[1] }), rows([['Склад', i[2]], ['Привід', i[4].join(', ').toLowerCase()]]),
      el('p', { className: 'price' }, el('small', { textContent: 'Приклад ціни' }), money(i[3])),
      el('button', { type: 'button', className: 'btn', textContent: 'Обрати', ariaLabel: 'Обрати букет ' + i[1], onclick() { $('item').value = i[1]; upd(); toForm(); } })))));
}
filter($('f1'), [['all', 'Усі'], ...[D, P, V, T].map(x => [x, x])], v => { occ = v; show(); });
filter($('f2'), [['all', 'Будь-який'], ['low', 'до 1500 грн'], ['mid', '1500–3000 грн'], ['high', '3000+ грн']], v => { bud = v; show(); });
show();
ITEMS.forEach(i => $('item').append(el('option', { textContent: i[1], value: i[1] })));
chips($('way'), 'way', ['Доставка', 'Самовивіз'], 'Доставка');
$('date').min = iso(0);
const upd = brief('example mirabell', () => {
  const f = new FormData($('brief')), g = k => (f.get(k) || '').trim(), lines = ['Букет: ' + (g('item') || 'порадьте мені')], missing = [];
  const ship = g('way') === 'Доставка', okDate = g('date') && g('date') >= $('date').min;
  okDate ? lines.push('Дата: ' + nice(g('date'))) : missing.push(g('date') ? 'майбутню дату' : 'дату');
  g('slot') ? lines.push('Час: ' + g('slot')) : missing.push('час');
  lines.push('Отримання: ' + (ship ? 'доставка' : 'самовивіз, вул. Івана Виговського, 100'));
  $('addrbox').hidden = !ship;
  if (ship) g('addr') ? lines.push('Адреса: ' + g('addr')) : missing.push('адресу');
  g('card') ? lines.push('Листівка: «' + g('card') + '»') : missing.push('текст у листівку');
  $('left').textContent = 'Залишилося символів: ' + (200 - $('card').value.length);
  return { lines, missing };
});""")

# ================================================================ example frankovs
build(
    "example-frankovs", name="example frankovs", c1="#3a1d10", c2="#fff1e2", accent="#f4a9a0", ico="3a1d10", ico2="f4a9a0",
    addr="вул. Угорська, 14Е, Львів", maps="вул. Угорська, 14Е, Львів", cta="Розрахувати торт",
    h1="Торт на свято: <mark>вага, начинка й декор</mark> без довгого листування",
    lead="Концепт сайту для кондитерської: клієнт вказує кількість гостей, а сторінка підказує вагу та складає бриф для кондитера.",
    hero="cake-3", hero_alt="Малюнок: триярусний торт із квітами",
    nav='<a class="opt" href="#faq">Питання</a>',
    css=""".preview > img { width: 100%; height: auto; aspect-ratio: 5/3; object-fit: cover; object-position: 50% 85%; border-radius: 18px; }
.guests { display: grid; grid-template-columns: 1fr 110px; gap: 16px; align-items: center; }
.guests input[type=range] { width: 100%; min-height: 44px; accent-color: var(--green); }
.tip { padding: 14px 18px; border-radius: 14px; background: var(--mine); font-weight: 700; }
""",
    main="""
<section class="wrap sec" id="catalog">
  <div class="sec-head"><h2>Начинки й десерти</h2><p class="lead">Склад, вага й алергени тут для прикладу. Не орієнтуйтеся на них, якщо маєте алергію: справжній склад знає лише кондитерська.</p></div>
  <div class="filter" id="f" role="group" aria-label="Тип"></div>
  <p class="count" id="count" role="status"></p>
  <div class="cards" id="cards"></div>
</section>
""" + FORM.format(cls="white ", h="Калькулятор торта", p="Вкажіть гостей, а вагу сторінка підкаже сама.",
                  extra="""<img id="cake" src="assets/cake-1.svg" alt="Малюнок обраного десерту" width="600" height="480" onerror="this.onerror=null;this.src='assets/fallback.svg'">
      """, fields="""
      <div class="field"><label class="lbl" for="item">Начинка або десерт</label><select class="inp" id="item" name="item"></select></div>
      <div class="field"><label class="lbl" for="guests">Скільки гостей?</label>
        <div class="guests"><input id="grange" type="range" min="2" max="80" value="12" aria-label="Кількість гостей, повзунок"><input class="inp" id="guests" type="number" min="1" max="200" value="12" inputmode="numeric"></div></div>
      <p class="tip field" id="tip" role="status"></p>
      <fieldset id="tierbox"><legend>Скільки ярусів?</legend><div class="chips" id="tiers"></div></fieldset>
      <div class="field"><label class="lbl" for="date">Дата свята</label><input class="inp" id="date" name="date" type="date"><p class="sub">У прикладі замовлення приймають щонайменше за 3 дні.</p></div>
      <fieldset><legend>Стиль декору</legend><div class="chips" id="deco"></div></fieldset>
      <label class="lbl" for="note">Референс декору</label>
      <textarea id="note" name="note" maxlength="500" placeholder="Посилання на фото або опис: кольори, напис, фігурки"></textarea>""") + """
<section class="wrap sec" id="faq">
  <div class="sec-head"><h2>Часті питання</h2><p class="lead">Відповіді для прикладу. Справжні умови впише власник.</p></div>
  <details open><summary>За скільки днів замовляти?</summary><p>Приклад: простий торт за 3 дні, багатоярусний за 7 днів.</p></details>
  <details><summary>Чи потрібна передоплата?</summary><p>Приклад: 50% після погодження брифу, решта під час отримання. На цій сторінці оплати немає.</p></details>
  <details><summary>Як перевозити торт?</summary><p>Приклад: у коробці, на рівній поверхні, з увімкненим кондиціонером. Багатоярусний торт краще замовити з доставкою.</p></details>
  <details><summary>Чи можна змінити начинку?</summary><p>Приклад: так, напишіть побажання в брифі, а кондитер підкаже, що поєднується.</p></details>
</section>
""",
    steps=steps(("Бриф", "Клієнт вказує гостей, дату й декор."), ("Погодження", "Кондитер уточнює деталі та називає ціну."),
                ("Випікання", "Торт готують на вибрану дату."), ("Свято", "Клієнт забирає торт або отримує доставку.")),
    js="""const ITEMS = [ // приклади, не справжні рецепти: [тип, файл, назва, склад, мінімум, одиниця, алергени]
  ['Начинки', 'raspberry', 'Ваніль і малина', 'ванільний бісквіт, крем-сир, малина', 1.5, 'кг', 'глютен, яйця, молоко'],
  ['Начинки', 'chocolate', 'Шоколад і вишня', 'шоколадний бісквіт, вершковий крем, вишня', 1.5, 'кг', 'глютен, яйця, молоко, соя'],
  ['Начинки', 'caramel', 'Карамель і горіх', 'медовий бісквіт, карамель, горіхи', 2, 'кг', 'глютен, яйця, молоко, горіхи'],
  ['Начинки', 'lemon', 'Лимон', 'ніжний бісквіт, лимонний курд, вершки', 1.5, 'кг', 'глютен, яйця, молоко'],
  ['Десерти', 'cupcakes', 'Капкейки', 'бісквіт, крем-сир, вишня', 6, 'шт', 'глютен, яйця, молоко'],
  ['Десерти', 'eclairs', 'Еклери', 'заварне тісто, крем, глазур', 6, 'шт', 'глютен, яйця, молоко, соя'],
  ['Десерти', 'cheesecake', 'Чізкейк', 'крем-сир, пісочна основа, ягоди', 1, 'кг', 'глютен, яйця, молоко'],
];
const num = n => String(n).replace('.', ',');
const TIERS = ['1 ярус', '2 яруси', '3 яруси'];
let own = false; // чи людина сама обрала яруси
function show(cat) {
  const list = ITEMS.filter(i => cat === 'Усі' || i[0] === cat);
  $('count').textContent = 'Показано прикладів: ' + list.length;
  $('cards').replaceChildren(...list.map(i => el('article', { className: 'card' }, pic(i[1], 'Малюнок: ' + i[2].toLowerCase()),
    el('div', { className: 'in' }, el('h3', { textContent: i[2] }), rows([['Склад', i[3]], ['Алергени', i[6]]]),
      el('p', { className: 'price' }, el('small', { textContent: 'Приклад мінімального замовлення' }), 'від ' + num(i[4]) + ' ' + i[5]),
      el('button', { type: 'button', className: 'btn', textContent: 'Обрати', ariaLabel: 'Обрати: ' + i[2], onclick() { $('item').value = i[2]; upd(); toForm(); } })))));
}
filter($('f'), ['Усі', 'Начинки', 'Десерти'].map(x => [x, x]), show); show('Усі');
ITEMS.forEach(i => $('item').append(el('option', { textContent: i[2], value: i[2] })));
chips($('tiers'), 'tiers', TIERS);
chips($('deco'), 'deco', ['Мінімалізм', 'Живі квіти', 'Ягоди', 'Шоколад', 'Дитячий', 'Свій варіант']);
$('date').min = iso(3);
$('grange').oninput = () => { $('guests').value = $('grange').value; };
$('guests').oninput = () => { $('grange').value = $('guests').value; };
$('tiers').addEventListener('change', () => { own = true; });
const upd = brief("example frankovs", () => {
  const i = ITEMS.find(x => x[2] === $('item').value), isCake = i[0] === 'Начинки', kg = i[5] === 'кг';
  const n = Math.min(200, Math.max(0, Math.floor(+$('guests').value || 0)));
  // 150 г на гостя з округленням до 0,5 кг; штучні десерти: по одному на гостя
  const need = kg ? Math.max(i[4], Math.ceil(n * 0.15 * 2 - 1e-9) / 2) : Math.max(i[4], n);
  const amount = num(need) + ' ' + i[5];
  $('tip').textContent = n ? `Гостей: ${n}. Підказка: приблизно ${amount}` + (kg ? ' (150 г на гостя)' : ' (по одному на гостя)') : 'Вкажіть кількість гостей від 1 до 200';
  $('tierbox').hidden = !isCake;
  if (isCake && !own) document.querySelectorAll('[name=tiers]')[need <= 2.5 ? 0 : need <= 5 ? 1 : 2].checked = true;
  const f = new FormData($('brief')), g = k => (f.get(k) || '').trim(), lines = [(isCake ? 'Торт, начинка: ' : 'Десерт: ') + i[2]], missing = [];
  n ? lines.push('Гостей: ' + n, (kg ? 'Вага: ' : 'Кількість: ') + 'приблизно ' + amount) : missing.push('кількість гостей');
  if (isCake) lines.push('Яруси: ' + (TIERS.indexOf(g('tiers')) + 1));
  g('date') && g('date') >= $('date').min ? lines.push('Дата: ' + nice(g('date'))) : missing.push(g('date') ? 'дату щонайменше за 3 дні' : 'дату');
  g('deco') ? lines.push('Стиль: ' + g('deco')) : missing.push('стиль декору');
  g('note') ? lines.push('Референс: ' + g('note')) : missing.push('референс');
  const src = 'assets/' + (isCake ? 'cake-' + (TIERS.indexOf(g('tiers')) + 1) : i[1]) + '.svg';
  if ($('cake').getAttribute('src') !== src) $('cake').src = src;
  return { lines, missing };
});""")
# ================================================================ Старі адреси
# Перехід зі старих посилань на нові, щоб вони не ламалися.
MOVED = """<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta http-equiv="refresh" content="0; url=/demos/{new}/">
<title>Сторінка переїхала</title>
</head>
<body><p>Демо-вітрина переїхала: <a href="/demos/{new}/">відкрити нову адресу</a></p></body>
</html>
"""
for old, new in (("dudych", "example-dudich"), ("mirabell", "example-mirabell"), ("frankovs", "example-frankovs")):
    (ROOT / old).mkdir(exist_ok=True)
    (ROOT / old / "index.html").write_text(MOVED.format(new=new), encoding="utf-8", newline="\n")
print("ok")
