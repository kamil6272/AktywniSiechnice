// Aktualności: wyświetla wpisy z bazy artefaktu (kolekcja "posts") na stronach publicznych.
// Kontenery: #news-latest (strona główna), #news-all (aktualnosci.html), #news-upcoming (wydarzenia.html).
{
  const KINDS = { aktualnosc: 'Aktualność', zapowiedz: 'Zapowiedź wydarzenia', relacja: 'Relacja', nabor: 'Zapisy i nabór', zbiorka: 'Zbiórka' };
  // Obszar wpisu: nazwa na karcie i kolor paska, jak na kartach projektów. Wpis bez obszaru to „Inne” z czarnym paskiem.
  const AREAS = { siatkowka: ['Siatkówka', 'c1'], tenis: ['Tenis stołowy i ziemny', 'c1'], seniorzy: ['Seniorzy', 'c2'], bezpieczenstwo: ['Bezpieczeństwo', 'c4'], edukacja: ['Zdrowie i edukacja', 'c5'], rekreacja: ['Rower i bieganie', 'c3'], zwierzeta: ['Pomoc zwierzętom', 'c3'], inne: ['Inne', ''] };
  const areaOf = (d) => (Object.hasOwn(AREAS, d.area) ? d.area : 'inne');
  // Wpis może mieć kilka obszarów: główny "area" (kolor karty) i dodatkowe w "tags".
  const tagsOf = (d) => {
    const out = [areaOf(d)];
    (Array.isArray(d.tags) ? d.tags : []).forEach((t) => { if (t !== 'inne' && Object.hasOwn(AREAS, t) && !out.includes(t)) out.push(t); });
    return out.length > 1 ? out.filter((t) => t !== 'inne') : out;
  };
  const FB = 'https://www.facebook.com/profile.php?id=61552461014780';
  const box = { latest: document.getElementById('news-latest'), all: document.getElementById('news-all'), upcoming: document.getElementById('news-upcoming') };
  const status = document.querySelectorAll('[data-news-status]');

  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const pad = (n) => String(n).padStart(2, '0');
  const today = () => { const d = new Date(); return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); };
  const isDate = (s) => typeof s === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(s);
  const fmt = (s) => { if (!isDate(s)) return ''; const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d).toLocaleDateString('pl-PL', { day: 'numeric', month: 'long', year: 'numeric' }); };
  const str = (v, max) => (typeof v === 'string' ? v : '').slice(0, max);
  const safeId = (id) => (typeof id === 'string' && /^[A-Za-z0-9_\-.~:@+]+$/.test(id) ? id : '');
  // Zdjęcie: plik strony (src: "images/...") albo zdjęcie dodane w panelu (id → /_blob/id).
  const photoUrl = (p) => {
    const src = p && typeof p === 'object' && typeof p.src === 'string' ? p.src : '';
    if (/^images\/[A-Za-z0-9_\-]+\.(jpe?g|png|webp)$/.test(src)) return src;
    const id = safeId(p && typeof p === 'object' ? p.id : p); return id ? '/_blob/' + id : '';
  };
  // Sponsorzy do mikro-paska w relacji (pole "sponsors": lista identyfikatorów).
  const SPONSORS = {
    'gmina-siechnice': ['Gmina Siechnice', 'https://www.siechnice.gmina.pl/'],
    'powiat-wroclawski': ['Powiat Wrocławski', 'https://www.powiatwroclawski.pl/'],
    'klimat-ok': ['Klimat OK', ''],
    'mokry-nos-studio': ['Mokry Nos Studio', ''],
    'ps-nieruchomosci': ['PS Nieruchomości', ''],
    'avo-tenis': ['Szkoła Tenisa Avo Tenis', ''],
    'pomagamy': ['PomagaMY', ''],
  };
  function sponsorStrip() {
    const ids = Object.keys(SPONSORS); // zawsze pełny skład, jak na stronie głównej
    const box = el('div', 'news-sponsors');
    box.append(el('span', 'news-sponsors__t', 'Wspierają:'));
    const ul = el('ul');
    ids.forEach((k) => {
      const [name, url] = SPONSORS[k];
      const im = el('img'); im.src = 'images/sponsorzy/' + k + '.png'; im.alt = name; im.title = name; im.loading = 'lazy';
      const w = url ? el('a') : el('span'); if (url) { w.href = url; w.rel = 'noopener'; }
      w.append(im); const li = el('li'); li.append(w); ul.append(li);
    });
    box.append(ul); return box;
  }
  const photoAlt = (p) => (p && typeof p === 'object' ? str(p.alt, 200) : '');
  const photoPos = (p) => { const v = p && typeof p === 'object' ? str(p.pos, 20) : ''; return /^\d{1,3}% \d{1,3}%$/.test(v) ? v : ''; };

  const setStatus = (text) => status.forEach((s) => { s.textContent = text; s.hidden = !text; });

  // Treść: akapity oddzielone pustą linią, linki https:// klikalne, reszta jako zwykły tekst.
  function richText(parent, text) {
    str(text, 20000).split(/\n\s*\n/).forEach((par) => {
      if (!par.trim()) return;
      const p = el('p');
      par.split(/(https:\/\/[^\s<>"']+)/g).forEach((part, i) => {
        if (i % 2) { const a = el('a', null, part); a.href = part; a.rel = 'noopener'; p.append(a); return; }
        part.split('\n').forEach((line, j) => { if (j) p.append(el('br')); p.append(document.createTextNode(line)); });
      });
      parent.append(p);
    });
  }
  function meta(d) {
    const m = el('p', 'news-meta');
    m.append(el('span', 'news-kind', tagsOf(d).map((t) => AREAS[t][0]).join(', ')), document.createTextNode(' · ' + (KINDS[d.kind] || KINDS.aktualnosc) + ' · ' + (str(d.dateLabel, 40) || fmt(d.date))));
    return m;
  }
  function eventLine(d) {
    if (!isDate(d.eventDate) && !str(d.place, 200)) return null;
    const parts = [];
    if (isDate(d.eventDate)) parts.push('Termin: ' + fmt(d.eventDate) + (str(d.eventTime, 20) ? ', ' + str(d.eventTime, 20) : ''));
    if (str(d.place, 200)) parts.push('Miejsce: ' + str(d.place, 200));
    return el('p', 'news-when', parts.join(' · '));
  }

  function card(id, d) {
    const li = el('li', ('card news-card ' + AREAS[areaOf(d)][1]).trim());
    const a = el('a'); a.href = 'aktualnosci.html#w-' + id;
    const photos = Array.isArray(d.photos) ? d.photos : [];
    const frame = el('div', 'frame');
    if (photos[0] && photoUrl(photos[0])) { const im = el('img'); im.src = photoUrl(photos[0]); im.alt = ''; if (photoPos(photos[0])) im.style.objectPosition = photoPos(photos[0]); if (photos[0].fit === 'contain') frame.classList.add('frame--fit'); im.loading = 'lazy'; frame.append(im); }
    else { frame.classList.add('frame--logo'); const im = el('img'); im.src = 'images/logo-160.png'; im.alt = ''; frame.append(im); }
    const body = (str(d.lead, 400) || str(d.body, 400)).replace(/\s+/g, ' ').trim();
    a.append(frame, meta(d), el('h3', null, str(d.title, 200)), el('p', 'news-excerpt', body.length > 220 ? body.slice(0, 220).replace(/\s\S*$/, '') + '…' : body), el('span', 'more', 'Czytaj dalej'));
    li.append(a);
    return li;
  }

  // Linki do poprzedniego (starszego) i następnego (nowszego) wpisu; lista "all" jest od najnowszych.
  function pager(id) {
    const i = all.findIndex(([x]) => x === id);
    const nav = el('nav', 'news-pager'); nav.setAttribute('aria-label', 'Inne wydarzenia');
    const link = (entry, cls, label) => {
      if (!entry) { nav.append(el('span', cls + ' is-empty')); return; }
      const a = el('a', cls); a.href = 'aktualnosci.html#w-' + entry[0];
      a.append(el('span', 'news-pager__dir', label), el('span', 'news-pager__title', str(entry[1].title, 200)));
      nav.append(a);
    };
    link(all[i + 1], 'news-pager__prev', '← Poprzednie');
    link(all[i - 1], 'news-pager__next', 'Następne →');
    return nav;
  }

  // Pełna relacja: tytuł, zajawka, opis, link i zdjęcia (pierwsze duże, kolejne po dwa w rzędzie).
  function article(id, d) {
    const art = el('article', 'news-article'); art.id = 'w-' + id;
    const photos = (Array.isArray(d.photos) ? d.photos : []).map((p) => [photoUrl(p), photoAlt(p), photoPos(p), !!(p && p.fit === 'contain')]).filter(([u]) => u).slice(0, 12);
    const back = el('a', 'news-back', '← Wszystkie aktualności'); back.href = 'aktualnosci.html';
    const text = el('div', 'news-article__text');
    text.append(back, meta(d), el('h2', null, str(d.title, 200)));
    const ev = eventLine(d); if (ev) text.append(ev);
    if (str(d.lead, 400)) text.append(el('p', 'news-lead', str(d.lead, 400)));
    richText(text, d.body);
    const link = str(d.link, 500);
    if (link.startsWith('https://')) { const p = el('p'); const a = el('a', 'btn btn--quiet', str(d.linkLabel, 60) || 'Więcej informacji'); a.href = link; a.rel = 'noopener'; p.append(a); text.append(p); }
    art.append(text);
    if (photos.length) {
      const g = el('ul', 'news-photos' + (photos.length === 1 ? ' news-photos--one' : '') + (photos.length % 2 === 0 ? ' news-photos--even' : ''));
      photos.forEach(([u, alt, pos, whole], i) => { const li = el('li'); const f = el('div', whole ? 'frame frame--whole' : 'frame'); const im = el('img'); im.src = u; if (pos) im.style.objectPosition = pos; im.alt = alt || (str(d.title, 120) + ', zdjęcie ' + (i + 1)); im.loading = i ? 'lazy' : 'eager'; f.append(im); li.append(f); g.append(li); });
      art.append(g);
    }
    art.append(sponsorStrip());
    return art;
  }


  function upcomingRow(id, d) {
    const li = el('li', 'news-upcoming');
    const when = el('span', 'when', isDate(d.eventDate) ? fmt(d.eventDate).replace(/ \d{4}$/, '') : 'Wkrótce');
    if (isDate(d.eventDate)) when.append(el('small', null, d.eventDate.slice(0, 4)));
    const h = el('h3'); const a = el('a', null, str(d.title, 200)); a.href = 'aktualnosci.html#w-' + id; h.append(a);
    const p = el('p', null, [str(d.place, 200), str(d.eventTime, 20)].filter(Boolean).join(' · ') || str(d.body, 160));
    li.append(when, h, p);
    return li;
  }

  let firstRender = true, filter = 'all';
  let all = [];
  function render() {
    if (box.latest) {
      const list = all.slice(0, 3);
      box.latest.replaceChildren(...list.map(([id, d]) => card(id, d)));
      box.latest.closest('[data-news-section]')?.toggleAttribute('hidden', !list.length);
    }
    if (box.all) {
      // #w-<id> w adresie: jedna pełna relacja; bez niego: karty ze zdjęciem i zajawką.
      const open = location.hash.startsWith('#w-') ? all.find(([id]) => 'w-' + id === location.hash.slice(1)) : null;
      document.querySelectorAll('.filters').forEach((f) => { f.hidden = !!open; });
      if (open) box.all.replaceChildren(article(open[0], open[1]), pager(open[0]));
      else {
        const list = all.filter(([, d]) => filter === 'all' || tagsOf(d).includes(filter));
        const ul = el('ul', 'cards news-cards'); ul.append(...list.map(([id, d]) => card(id, d)));
        box.all.replaceChildren(ul);
        if (!list.length) box.all.append(el('p', 'news-empty', all.length ? 'Nie ma jeszcze wpisów z tego obszaru.' : 'Nie ma jeszcze wpisów. Bieżące informacje znajdziesz na Facebooku.'));
      }
    }
    if (box.upcoming) {
      const t = today();
      const list = all.filter(([, d]) => d.kind === 'zapowiedz' && (!isDate(d.eventDate) || d.eventDate >= t)).sort((a, b) => (a[1].eventDate || '9').localeCompare(b[1].eventDate || '9'));
      box.upcoming.replaceChildren(...list.map(([id, d]) => upcomingRow(id, d)));
      box.upcoming.hidden = !list.length;
    }
    if (firstRender && box.all && location.hash.startsWith('#w-') && document.getElementById(location.hash.slice(1))) {
      firstRender = false; requestAnimationFrame(() => box.all.scrollIntoView({ block: 'start' }));
    }
  }

  addEventListener('hashchange', () => { if (!box.all) return; render(); box.all.scrollIntoView({ block: 'start' }); });
  // Otwarta relacja: strzałki ← → na klawiaturze i przesunięcie palcem działają jak przyciski Poprzednie / Następne.
  const turn = (dir) => { const a = box.all?.querySelector('a.news-pager__' + dir); if (a) location.hash = a.hash; return !!a; };
  addEventListener('keydown', (e) => {
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
    if (e.defaultPrevented || e.repeat || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || e.target.closest?.('input, textarea, select, [contenteditable]')) return;
    if (turn(e.key === 'ArrowLeft' ? 'prev' : 'next')) e.preventDefault();
  });
  let touch = null;
  box.all?.addEventListener('touchstart', (e) => {
    const t = e.touches[0], edge = 24; // brzeg ekranu zostaje dla gestu „wstecz” telefonu
    touch = e.touches.length === 1 && t.clientX > edge && t.clientX < innerWidth - edge && !((window.visualViewport?.scale || 1) > 1.05) ? { x: t.clientX, y: t.clientY, at: e.timeStamp } : null;
  }, { passive: true });
  box.all?.addEventListener('touchcancel', () => { touch = null; });
  box.all?.addEventListener('touchend', (e) => {
    if (!touch) return;
    const t = e.changedTouches[0], dx = t.clientX - touch.x, dy = t.clientY - touch.y, quick = e.timeStamp - touch.at < 800;
    touch = null;
    if (quick && Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) turn(dx > 0 ? 'prev' : 'next');
  });
  document.querySelectorAll('[data-news-filter]').forEach((b) => b.addEventListener('click', () => {
    filter = b.dataset.newsFilter;
    document.querySelectorAll('[data-news-filter]').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    render();
  }));

  // Wpisy zapisane na stałe w posts.json: widzi je każdy, także bez logowania do claude.ai.
  let staticDocs = [], dbDocs = [];
  function useDocs(list, fromDb) {
    if (fromDb) dbDocs = list; else staticDocs = list;
    const ids = new Set(dbDocs.map(([id]) => id));
    list = [...staticDocs.filter(([id]) => !ids.has(id)), ...dbDocs];
    all = list.filter(([id, d]) => safeId(id) && d && d.published === true && str(d.title, 200))
      .sort((a, b) => str(b[1].date, 10).localeCompare(str(a[1].date, 10)) || (Number(b[1].createdAt) || 0) - (Number(a[1].createdAt) || 0));
    render();
  }
  async function loadStatic() {
    try { const r = await fetch('posts.json', { cache: 'no-cache' }); if (!r.ok) return false; const j = await r.json();
      if (!Array.isArray(j.posts)) return false; useDocs(j.posts.map((d) => [d && d.id, d])); return true; } catch { return false; }
  }
  // Pasek redakcji: widoczny tylko dla właściciela i Edytorów, prowadzi do panelu.
  async function editorBar() {
    try {
      const user = await window.claude?.use?.('user');
      if (!(await user?.canEdit?.())) return;
      const bar = el('div', 'editbar'); const c = el('div', 'container');
      const a = el('a', 'btn btn--small', 'Dodaj wpis'); a.href = 'panel.html';
      c.append(el('span', null, 'Redakcja: dodawaj i poprawiaj aktualności w panelu.'), a); bar.append(c);
      document.getElementById('main')?.prepend(bar);
    } catch {}
  }
  editorBar();
  async function start() {
    setStatus('Wczytuję aktualności…');
    const hasStatic = await loadStatic();
    if (hasStatic) setStatus('');
    if (!window.claude?.use) { if (!hasStatic) setStatus('Bieżące informacje znajdziesz na Facebooku.'); return; }
    let timer = hasStatic ? 0 : setTimeout(() => setStatus('Nie udało się jeszcze wczytać aktualności. Bieżące informacje są też na Facebooku.'), 10000);
    const db = await claude.use('db');
    if (!db) { clearTimeout(timer); setStatus(hasStatic ? '' : 'Bieżące informacje znajdziesz na Facebooku.'); return; }
    db.collection('posts').onSnapshot((snap) => {
      if (snap.metadata.fromCache && !snap.docs.length && hasStatic) return;
      if (!snap.metadata.fromCache) { clearTimeout(timer); timer = 0; setStatus(''); }
      useDocs(snap.docs.filter((s) => s.exists).map((s) => [s.id, s.data()]), true);
    }, () => { clearTimeout(timer); setStatus(hasStatic ? '' : 'Aktualności są chwilowo niedostępne. Bieżące informacje są na Facebooku.'); });
  }
  if (box.latest || box.all || box.upcoming) {
    start();
  }
}
