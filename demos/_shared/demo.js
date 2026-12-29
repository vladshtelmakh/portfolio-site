/* Спільні дрібниці демо-вітрин: картки, фільтри, заявка в Telegram. */
const TG = 'https://t.me/NEMO_Frag';
const $ = id => document.getElementById(id);

function el(tag, props = {}, ...kids) {
  const n = Object.assign(document.createElement(tag), props);
  n.append(...kids.filter(k => k != null));
  return n;
}
// Картинка із запасною, якщо файл не завантажився
function pic(name, alt) {
  const i = el('img', { alt, width: 600, height: 480, loading: 'lazy' });
  i.onerror = () => { i.onerror = null; i.src = 'assets/fallback.svg'; };
  i.src = `assets/${name}.svg`;
  return i;
}
function rows(list) {
  return el('dl', {}, ...list.map(([k, v]) => el('div', {}, el('dt', { textContent: k + ': ' }), el('dd', { textContent: v }))));
}
// Кнопки-фільтри: перша завжди «все»
function filter(box, list, onPick) {
  const bs = list.map(([value, label]) => el('button', { type: 'button', textContent: label, onclick() { pick(value); } }));
  function pick(v) { bs.forEach((b, i) => b.setAttribute('aria-pressed', list[i][0] === v)); onPick(v); }
  box.append(...bs);
  bs.forEach((b, i) => b.setAttribute('aria-pressed', i === 0));
}
function chips(box, name, list, checked) {
  list.forEach(x => box.append(el('label', {}, el('input', { type: 'radio', name, value: x, checked: x === checked }), el('span', { textContent: x }))));
}
const money = n => String(n).replace(/\B(?=(\d{3})+$)/g, '\u00a0') + ' грн';
const iso = add => { const d = new Date(); d.setDate(d.getDate() + add); return [d.getFullYear(), String(d.getMonth() + 1).padStart(2, '0'), String(d.getDate()).padStart(2, '0')].join('-'); };
const nice = s => s.split('-').reverse().join('.');

// make() повертає { lines: [...], missing: [...] }
function brief(title, make) {
  const upd = () => {
    const { lines, missing } = make();
    const t = [`Привіт, Владе! Пишу з демо-вітрини «${title}» (це концепт, не справжнє замовлення).`, '', ...lines].join('\n');
    $('out').textContent = t;
    $('send').href = TG + '?text=' + encodeURIComponent(t);
    $('st').textContent = missing.length ? 'Ще можна вказати: ' + missing.join(', ') + '.' : 'Усе заповнено. Сторінка нічого не зберігає.';
  };
  $('brief').addEventListener('input', upd);
  $('brief').addEventListener('submit', e => e.preventDefault());
  $('copy').onclick = async () => {
    const t = $('out').textContent; let ok = false;
    try { await navigator.clipboard.writeText(t); ok = true; } catch {
      // Запасний спосіб: сайт без https не має доступу до clipboard
      const a = el('textarea', { value: t }); a.style.cssText = 'position:fixed;opacity:0';
      document.body.append(a); a.select(); try { ok = document.execCommand('copy'); } catch {} a.remove(); $('copy').focus({ preventScroll: true });
    }
    $('st').textContent = ok ? 'Скопійовано. Тепер вставте текст у чат.' : 'Не вдалося скопіювати. Виділіть текст вручну.';
  };
  upd();
  return upd;
}
const toForm = () => $('request').scrollIntoView();
