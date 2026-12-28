// Panel redakcji: dodawanie, edycja i usuwanie wpisów (kolekcja "posts"), zdjęcia przez "assets".
{
  const KINDS = { aktualnosc: 'Aktualność', zapowiedz: 'Zapowiedź wydarzenia', relacja: 'Relacja', nabor: 'Zapisy i nabór', zbiorka: 'Zbiórka' };
  const MAX_PHOTOS = 12;
  const $ = (id) => document.getElementById(id);
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const pad = (n) => String(n).padStart(2, '0');
  const today = () => { const d = new Date(); return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); };
  const isDate = (s) => typeof s === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(s);
  const fmt = (s) => { if (!isDate(s)) return ''; const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d).toLocaleDateString('pl-PL', { day: 'numeric', month: 'short', year: 'numeric' }); };
  const str = (v, max) => (typeof v === 'string' ? v : '').slice(0, max);
  const safeId = (id) => (typeof id === 'string' && /^[A-Za-z0-9_\-.~:@+]+$/.test(id) ? id : '');

  const F = { title: $('f-title'), lead: $('f-lead'), kind: $('f-kind'), area: $('f-area'), date: $('f-date'), eventDate: $('f-event'), eventTime: $('f-time'), place: $('f-place'), body: $('f-body'), link: $('f-link'), linkLabel: $('f-linklabel'), published: $('f-pub') };
  const gate = $('gate'), editor = $('editor'), msg = $('f-msg'), list = $('entries'), listMsg = $('entries-msg');
  const form = $('post-form'), saveBtn = $('f-save'), photosBox = $('f-photos'), fileIn = $('f-file'), upMsg = $('f-upmsg'), formTitle = $('form-title');

  let db = null, assets = null, posts = null;
  let editingId = '', editingCreated = 0, photos = [], entries = [], saving = false, uploading = 0;

  const say = (t, kind) => { msg.textContent = t; msg.dataset.kind = kind || ''; };
  const toggleEvent = () => { $('event-fields').hidden = F.kind.value !== 'zapowiedz'; };

  function readForm() {
    return { title: F.title.value, lead: F.lead.value, kind: F.kind.value, area: F.area.value, date: F.date.value, eventDate: F.eventDate.value, eventTime: F.eventTime.value, place: F.place.value, body: F.body.value, link: F.link.value, linkLabel: F.linkLabel.value, published: F.published.checked, tags: [...document.querySelectorAll('input[name="f-tag"]:checked')].map((c) => c.value).filter((t) => t !== F.area.value) };
  }
  function fillForm(d) {
    F.title.value = str(d.title, 200); F.lead.value = str(d.lead, 300); F.kind.value = KINDS[d.kind] ? d.kind : 'aktualnosc'; F.area.value = str(d.area, 40); if (F.area.selectedIndex < 0) F.area.value = 'inne'; F.date.value = isDate(d.date) ? d.date : today();
    F.eventDate.value = isDate(d.eventDate) ? d.eventDate : ''; F.eventTime.value = str(d.eventTime, 20); F.place.value = str(d.place, 200);
    const tags = Array.isArray(d.tags) ? d.tags : []; document.querySelectorAll('input[name="f-tag"]').forEach((c) => { c.checked = tags.includes(c.value); });
    F.body.value = str(d.body, 20000); F.link.value = str(d.link, 500); F.linkLabel.value = str(d.linkLabel, 60); F.published.checked = d.published !== false;
    toggleEvent();
  }
  function resetForm() {
    editingId = ''; editingCreated = 0; photos = [];
    fillForm({ date: today(), published: true });
    renderPhotos(); formTitle.textContent = 'Nowy wpis'; saveBtn.textContent = 'Zapisz wpis'; $('f-cancel').hidden = true;
  }

  function renderPhotos() {
    photosBox.replaceChildren(...photos.map((p, i) => {
      const li = el('li');
      const im = el('img'); im.src = '/_blob/' + p.id; im.alt = 'Zdjęcie ' + (i + 1);
      const bar = el('div', 'ph-bar');
      if (i > 0) { const b = el('button', 'ph-btn', 'Na okładkę'); b.type = 'button'; b.addEventListener('click', () => { photos.unshift(...photos.splice(i, 1)); renderPhotos(); snap(); }); bar.append(b); }
      else bar.append(el('span', 'ph-cover', 'Okładka'));
      const x = el('button', 'ph-btn', 'Usuń'); x.type = 'button'; x.setAttribute('aria-label', 'Usuń zdjęcie ' + (i + 1));
      x.addEventListener('click', () => { photos.splice(i, 1); renderPhotos(); snap(); });
      bar.append(x); li.append(im, bar); return li;
    }));
    fileIn.disabled = !assets || photos.length >= MAX_PHOTOS;
    $('f-photocount').textContent = photos.length + ' z ' + MAX_PHOTOS;
  }

  // Zmniejsza zdjęcie do 1600 px i zapisuje jako JPEG (usuwa też dane EXIF, w tym GPS).
  async function shrink(file) {
    const bmp = await createImageBitmap(file, { imageOrientation: 'from-image' });
    const k = Math.min(1, 1600 / Math.max(bmp.width, bmp.height));
    const c = document.createElement('canvas'); c.width = Math.round(bmp.width * k); c.height = Math.round(bmp.height * k);
    c.getContext('2d').drawImage(bmp, 0, 0, c.width, c.height); bmp.close?.();
    return await new Promise((res, rej) => c.toBlob((b) => (b ? res(b) : rej(new Error('toBlob'))), 'image/jpeg', 0.82));
  }
  fileIn.addEventListener('change', async () => {
    const files = [...fileIn.files].filter((f) => f.type.startsWith('image/')).slice(0, MAX_PHOTOS - photos.length);
    fileIn.value = '';
    if (!files.length || !assets) return;
    uploading += files.length; saveBtn.disabled = true;
    for (const f of files) {
      upMsg.textContent = 'Wysyłam zdjęcie: ' + f.name + '…';
      try { const blob = await shrink(f).catch(() => f); const r = await assets.upload(blob); photos.push({ id: r.id }); renderPhotos(); snap(); }
      catch (e) { upMsg.textContent = 'Nie udało się wysłać ' + f.name + ': ' + (e && e.message ? e.message : 'błąd'); }
      uploading--;
    }
    if (!upMsg.textContent.startsWith('Nie udało')) upMsg.textContent = '';
    saveBtn.disabled = saving || uploading > 0;
  });

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (saving || uploading || !posts) return;
    const v = readForm();
    v.title = v.title.trim(); v.lead = v.lead.trim(); v.link = v.link.trim();
    if (!v.title) { say('Wpisz tytuł.', 'err'); F.title.focus(); return; }
    if (!isDate(v.date)) { say('Podaj datę wpisu.', 'err'); F.date.focus(); return; }
    if (v.link && !v.link.startsWith('https://')) { say('Link musi zaczynać się od https://', 'err'); F.link.focus(); return; }
    if (v.kind !== 'zapowiedz') { v.eventDate = ''; v.eventTime = ''; }
    const now = Date.now();
    const data = { ...v, photos: photos.map((p) => ({ id: p.id })), createdAt: editingCreated || now, updatedAt: now };
    saving = true; saveBtn.disabled = true; say('Zapisuję…');
    try {
      const ref = editingId ? posts.doc(editingId) : posts.doc();
      await ref.set(data);
      say(v.published ? 'Zapisano. Wpis jest widoczny w Aktualnościach.' : 'Zapisano jako szkic. Nie jest jeszcze widoczny na stronie.', 'ok');
      resetForm(); snap();
    } catch (err) {
      say(err && err.code === 'quota_exceeded' ? 'Baza jest pełna. Usuń stare wpisy i spróbuj ponownie.' : err && err.code === 'invalid_argument' ? 'Nie masz uprawnień do zapisu (potrzebna rola Edytora) albo wpis jest za długi.' : 'Nie udało się zapisać. Spróbuj za chwilę.', 'err');
    } finally { saving = false; saveBtn.disabled = uploading > 0; }
  });
  $('f-cancel').addEventListener('click', () => { resetForm(); say(''); snap(); });
  F.kind.addEventListener('change', toggleEvent);

  function renderList() {
    if (!entries.length) { list.replaceChildren(); listMsg.textContent = 'Nie ma jeszcze wpisów. Dodaj pierwszy w formularzu.'; return; }
    listMsg.textContent = '';
    list.replaceChildren(...entries.map(([id, d]) => {
      const li = el('li', 'entry' + (id === editingId ? ' is-editing' : ''));
      const info = el('div', 'entry__info');
      const m = el('p', 'entry__meta', (KINDS[d.kind] || 'Aktualność') + ' · ' + fmt(d.date));
      if (d.published !== true) m.append(el('span', 'entry__draft', 'Szkic'));
      info.append(m, el('p', 'entry__title', str(d.title, 200) || '(bez tytułu)'));
      const acts = el('div', 'entry__acts');
      const ed = el('button', 'btn btn--quiet btn--small', 'Edytuj'); ed.type = 'button';
      ed.addEventListener('click', () => { editingId = id; editingCreated = Number(d.createdAt) || 0; photos = (Array.isArray(d.photos) ? d.photos : []).map((p) => ({ id: safeId(p && p.id) })).filter((p) => p.id); fillForm(d); renderPhotos(); formTitle.textContent = 'Edycja wpisu'; saveBtn.textContent = 'Zapisz zmiany'; $('f-cancel').hidden = false; say(''); renderList(); snap(); F.title.focus(); });
      const pub = el('button', 'btn btn--quiet btn--small', d.published === true ? 'Ukryj' : 'Opublikuj'); pub.type = 'button';
      pub.addEventListener('click', async () => { pub.disabled = true; try { await posts.doc(id).set({ ...d, published: d.published !== true, updatedAt: Date.now() }); } catch { say('Nie udało się zmienić widoczności.', 'err'); } pub.disabled = false; });
      const del = el('button', 'btn btn--quiet btn--small', 'Usuń'); del.type = 'button';
      del.addEventListener('click', () => {
        const ask = el('div', 'entry__confirm'); ask.append(el('span', null, 'Usunąć ten wpis i jego zdjęcia?'));
        const yes = el('button', 'btn btn--small', 'Tak, usuń'); yes.type = 'button';
        const no = el('button', 'btn btn--quiet btn--small', 'Anuluj'); no.type = 'button';
        no.addEventListener('click', () => { ask.remove(); acts.hidden = false; del.focus(); });
        yes.addEventListener('click', async () => {
          yes.disabled = true;
          try {
            await posts.doc(id).delete();
            for (const p of Array.isArray(d.photos) ? d.photos : []) { const pid = safeId(p && p.id); if (pid && assets) await assets.delete(pid).catch(() => {}); }
            if (editingId === id) resetForm();
            say('Usunięto wpis.', 'ok');
          } catch { yes.disabled = false; say('Nie udało się usunąć wpisu.', 'err'); }
        });
        ask.append(yes, no); acts.hidden = true; li.append(ask); yes.focus();
      });
      acts.append(ed, pub, del);
      li.append(info, acts);
      return li;
    }));
  }

  // Przywracanie niezapisanego formularza po odświeżeniu strony (np. po nowej wersji).
  const snap = () => window.claude?.hot?.snapshot?.(() => ({ v: readForm(), photos, editingId, editingCreated }));
  form.addEventListener('input', snap); form.addEventListener('change', snap);

  async function start(saved) {
    resetForm();
    if (saved && saved.v) { fillForm(saved.v); photos = Array.isArray(saved.photos) ? saved.photos.filter((p) => p && safeId(p.id)) : []; editingId = safeId(saved.editingId); editingCreated = Number(saved.editingCreated) || 0; if (editingId) { formTitle.textContent = 'Edycja wpisu'; saveBtn.textContent = 'Zapisz zmiany'; $('f-cancel').hidden = false; } renderPhotos(); }
    gate.textContent = 'Sprawdzam uprawnienia…';
    const user = await claude.use('user');
    const canEdit = (await user?.canEdit?.()) ?? null;
    db = await claude.use('db');
    if (!db) { gate.textContent = 'Zaloguj się do claude.ai, żeby korzystać z panelu.'; return; }
    if (canEdit === false) { gate.textContent = 'Panel jest dostępny tylko dla redakcji. Poproś właściciela strony o rolę Edytora.'; return; }
    assets = await claude.use('assets');
    posts = db.collection('posts');
    gate.hidden = true; editor.hidden = false;
    if (!assets) upMsg.textContent = 'Dodawanie zdjęć jest niedostępne w tym widoku.';
    renderPhotos();
    listMsg.textContent = 'Wczytuję wpisy…';
    const timer = setTimeout(() => { listMsg.textContent = 'Nie udało się jeszcze wczytać wpisów. Sprawdź połączenie.'; }, 10000);
    posts.onSnapshot((s) => {
      entries = s.docs.filter((x) => x.exists && safeId(x.id)).map((x) => [x.id, x.data()]).sort((a, b) => str(b[1].date, 10).localeCompare(str(a[1].date, 10)) || (Number(b[1].createdAt) || 0) - (Number(a[1].createdAt) || 0));
      if (!s.metadata.fromCache) clearTimeout(timer);
      renderList();
    }, () => { clearTimeout(timer); listMsg.textContent = 'Lista wpisów jest chwilowo niedostępna.'; });
  }
  if (!window.claude?.use) { gate.textContent = 'Panel działa tylko na stronie otwartej w claude.ai.'; }
  else if (window.claude?.hot?.ready) window.claude.hot.ready(start); else start(window.claude?.hot?.data ?? {});
}
