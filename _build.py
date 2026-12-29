# Generator podstron Aktywni Siechnice. Wspólne menu i stopka są tutaj, treść każdej strony niżej.
# Uruchom: python3 _build.py  (wynik: pliki *.html obok tego skryptu)
import os, html
D = os.path.dirname(os.path.abspath(__file__))
FB = "https://www.facebook.com/profile.php?id=61552461014780"
FORM = "https://forms.gle/bFNAsDKoPNz28dwBA"
# Adres strony po publikacji, np. "https://aktywnisiechnice.pl" (bez ukośnika na końcu).
# Pusty: bez canonical, og:url, og:image i sitemap.xml (nie wiemy jeszcze, pod jakim adresem będzie strona).
SITE = "https://www.aktywnisiechnice.pl"
SITEMAP = []
import json as _json
ORG_LD = _json.dumps({
    "@context": "https://schema.org",
    "@type": ["SportsOrganization", "NGO"],
    "name": "Stowarzyszenie Aktywni Siechnice",
    "alternateName": "Aktywni Siechnice",
    "description": "Stowarzyszenie (organizacja pozarządowa) z gminy Siechnice w powiecie wrocławskim: siatkówka dla dzieci, młodzieży i dorosłych, turnieje siatkówki, tenis stołowy, zajęcia dla seniorów, bezpieczeństwo i pomoc zwierzętom.",
    "sport": ["Siatkówka", "Siatkówka plażowa", "Tenis stołowy"],
    "foundingDate": "2023-12-09",
    "url": SITE + "/" if SITE else None,
    "logo": SITE + "/images/logo-160.png" if SITE else None,
    "email": "aktywnisiechnice@gmail.com",
    "telephone": "+48661455403",
    "taxID": "8961633213",
    "address": {"@type": "PostalAddress", "streetAddress": "ul. Sportowa 2A/4", "postalCode": "55-011", "addressLocality": "Siechnice", "addressRegion": "dolnośląskie", "addressCountry": "PL"},
    "areaServed": [{"@type": "City", "name": "Siechnice"}, {"@type": "AdministrativeArea", "name": "Gmina Siechnice"}, {"@type": "AdministrativeArea", "name": "Powiat wrocławski"}],
    "sameAs": [FB],
}, ensure_ascii=False)
ORG_LD = _json.dumps({k: v for k, v in _json.loads(ORG_LD).items() if v is not None}, ensure_ascii=False)

MENU = [
    ("index.html", "Start", []),
    ("o-nas.html", "O nas", [
        ("o-nas.html#kim-jestesmy", "Kim jesteśmy", "Stowarzyszenie od 2023 r."),
        ("o-nas.html#cele", "Nasze cele", "Z regulaminu"),
        ("o-nas.html#zarzad", "Zarząd", "Pięć osób, społecznie"),
        ("o-nas.html#dolacz", "Jak dołączyć", "Członkostwo i wolontariat"),
        ("o-nas.html#kontakt", "Kontakt i dane", "E-mail, telefon, adres"),
    ]),
    ("projekty.html", "Co robimy", [
        ("projekty.html#siatkowka", "Siatkówka", "Dzieci, młodzież, dorośli"),
        ("projekty.html#tenis", "Tenis stołowy i ziemny", ""),
        ("projekty.html#seniorzy", "Seniorzy", ""),
        ("projekty.html#bezpieczenstwo", "Bezpieczeństwo", "Survival, pierwsza pomoc"),
        ("projekty.html#edukacja", "Zdrowie i edukacja", ""),
        ("projekty.html#rekreacja", "Rower i bieganie", ""),
        ("projekty.html#zwierzeta", "Pomoc zwierzętom", ""),
    ]),
    ("aktualnosci.html", "Aktualności", []),
    ("zapisy.html", "Zapisy", [
        ("zapisy.html#dorosli", "Siatkówka: dorośli", "Grupy na różnych poziomach"),
        ("zapisy.html#dzieci", "Siatkówka: dzieci i młodzież", "Formularz zapisów"),
        ("zapisy.html#seniorzy", "Seniorzy", "Angielski i taniec"),
        ("zapisy.html#turnieje", "Turnieje i wyjazdy", ""),
    ]),
    ("galeria.html", "Galeria", [
        ("galeria.html#hala", "Turnieje w hali", ""),
        ("galeria.html#plaza", "Siatkówka plażowa", ""),
        ("galeria.html#zajecia", "Zajęcia i wyjazdy", ""),
    ]),
]

def nav(cur):
    items = []
    for i, (href, label, subs) in enumerate(MENU):
        ac = ' aria-current="page"' if href == cur else ''
        if not subs:
            items.append(f'<li><a href="{href}"{ac}>{label}</a></li>')
            continue
        sid = f"sub-{i}"
        lis = "".join(f'<li><a href="{h}">{l}{f"<small>{s}</small>" if s else ""}</a></li>' for h, l, s in subs)
        items.append(f'<li class="has-sub"><a href="{href}"{ac}>{label}</a><button class="sub-btn" type="button" aria-expanded="false" aria-controls="{sid}" aria-label="Pokaż podmenu: {label}"></button><ul class="sub" id="{sid}">{lis}</ul></li>')
    items.append('<li class="menu__give"><a class="btn" href="wesprzyj.html">Wesprzyj nas</a></li>')
    give_cur = ' aria-current="page"' if cur == "wesprzyj.html" else ''
    return f'''<header class="nav">
  <div class="container">
    <a class="wordmark" href="index.html" aria-label="Aktywni Siechnice, strona główna"><img src="images/logo-160.png" width="52" height="52" alt=""><img class="wordmark__text" src="images/wordmark-ink.png" width="400" height="148" alt=""></a>
    <nav class="mainnav" aria-label="Główna">
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
      <ul class="menu" id="menu">
        {"".join(items)}
      </ul>
      <a class="btn btn--quiet btn--small" href="wesprzyj.html"{give_cur}>Wesprzyj</a>
    </nav>
  </div>
  <div class="band" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
</header>'''

FOOT = f'''<footer class="footer">
  <div class="container">
    <p class="footer__mast"><img src="images/logo-160.png" width="132" height="132" alt=""><img class="footer__word" src="images/wordmark-paper.png" width="900" height="334" alt="Aktywni Siechnice"></p>
    <div class="footer__cols">
      <div><p>O nas</p><ul><li><a href="o-nas.html#kim-jestesmy">Kim jesteśmy</a></li><li><a href="o-nas.html#zarzad">Zarząd</a></li><li><a href="o-nas.html#dolacz">Jak dołączyć</a></li><li><a href="o-nas.html#kontakt">Kontakt</a></li></ul></div>
      <div><p>Co robimy</p><ul><li><a href="projekty.html#siatkowka">Siatkówka</a></li><li><a href="projekty.html#tenis">Tenis</a></li><li><a href="projekty.html#seniorzy">Seniorzy</a></li><li><a href="projekty.html#bezpieczenstwo">Bezpieczeństwo</a></li><li><a href="projekty.html#zwierzeta">Zwierzęta</a></li></ul></div>
      <div><p>Aktualności</p><ul><li><a href="aktualnosci.html">Wszystkie wpisy</a></li><li><a href="zapisy.html">Zapisy</a></li><li><a href="galeria.html">Galeria</a></li><li><a href="panel.html">Panel redakcji</a></li></ul></div>
      <div><p>Kontakt</p><ul><li><a href="mailto:aktywnisiechnice@gmail.com">aktywnisiechnice@gmail.com</a></li><li><a href="tel:+48661455403">661 455 403</a></li><li><a href="{FB}" rel="noopener">Facebook</a></li><li><a href="wesprzyj.html">Wesprzyj nas</a></li></ul></div>
    </div>
    <small>Stowarzyszenie Aktywni Siechnice, stowarzyszenie zwykłe wpisane 13 grudnia 2023 r. pod poz. 100 do ewidencji Starosty Powiatu Wrocławskiego, NIP 896-163-32-13. ul. Sportowa 2A/4, 55-011 Siechnice.</small>
    <small class="partners">Współpracujemy z Gminą Siechnice, Powiatem Wrocławskim, Radą Mieszkańców Siechnic, Młodzieżową Radą Gminy Siechnice, Radą Seniorów Gminy Siechnice, Radą Sportu Gminy Siechnice, Radą ds. Osób z Niepełnosprawnościami, CUS Siechnice i OSP Siechnice. Wspierają nas Szkoła Tenisa Avo Tenis, Klimat OK, Mokry Nos Studio, PS Nieruchomości i PomagaMY.</small>
    <small data-credits>Zdjęcia: archiwum stowarzyszenia, fot. m.in. Wojciech (Vojtek) Kaczkowski i Iga Sandomierska.</small>
  </div>
</footer>'''

NAVJS = '''<script>
{
  const header = document.querySelector('.nav');
  const menuBtn = header.querySelector('.menu-btn');
  const subs = [...header.querySelectorAll('.has-sub')];
  const closeAll = (except) => subs.forEach((li) => { if (li !== except) { li.classList.remove('open'); li.querySelector('.sub-btn').setAttribute('aria-expanded', 'false'); } });
  subs.forEach((li) => {
    const b = li.querySelector('.sub-btn');
    b.addEventListener('click', (e) => { e.stopPropagation(); const on = !li.classList.contains('open'); closeAll(li); li.classList.toggle('open', on); b.setAttribute('aria-expanded', String(on)); });
  });
  menuBtn.addEventListener('click', () => { const on = !header.classList.contains('is-open'); header.classList.toggle('is-open', on); menuBtn.setAttribute('aria-expanded', String(on)); menuBtn.textContent = on ? 'Zamknij' : 'Menu'; });
  document.addEventListener('click', (e) => { if (!header.contains(e.target)) closeAll(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') { const open = subs.find((li) => li.classList.contains('open')); closeAll(); if (open) open.querySelector('.sub-btn').focus(); } });
  header.querySelectorAll('.menu a').forEach((a) => a.addEventListener('click', () => { header.classList.remove('is-open'); menuBtn.setAttribute('aria-expanded', 'false'); menuBtn.textContent = 'Menu'; closeAll(); }));
}
</script>'''

def page(fname, title, desc, body, search=None, extra_js="", robots=False, ld=""):
    s = f'\n<meta name="claude:search" content="{html.escape(search)}">' if search else ''
    url = SITE + "/" + ("" if fname == "index.html" else fname) if SITE else ""
    seo = (f'\n<meta property="og:type" content="website">\n<meta property="og:locale" content="pl_PL">\n<meta property="og:site_name" content="Aktywni Siechnice">'
           f'\n<meta property="og:title" content="{html.escape(title)}">\n<meta property="og:description" content="{html.escape(desc)}">')
    if url and not robots:
        seo += f'\n<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n<meta property="og:image" content="{SITE}/images/kim-jestesmy-zespol.jpg">'
        SITEMAP.append(url)
    if ld: seo += f'\n<script type="application/ld+json">{ld}</script>'
    doc = f'''<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>{s}
<meta name="description" content="{html.escape(desc)}">{'<meta name="robots" content="noindex, nofollow">' if robots else ''}{seo}
<link rel="icon" href="images/logo-160.png">
<script>document.documentElement.classList.add('js');</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,500..800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;1,8..60,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<link rel="stylesheet" href="site.css">
</head>
<body>
<a class="skip" href="#main">Przejdź do treści</a>
{nav(fname)}
<main id="main">
{body}
</main>
{FOOT}
{NAVJS}
{extra_js}
</body>
</html>
'''
    open(os.path.join(D, fname), "w", encoding="utf-8").write(doc)

def head(crumb, h1, lead, toc=()):
    t = "".join(f'<li><a href="#{i}">{l}</a></li>' for i, l in toc)
    return f'''<section class="pagehead" aria-labelledby="ph">
  <div class="container">
    <p class="crumbs"><a href="index.html">Start</a> / {crumb}</p>
    <h1 id="ph">{h1}</h1>
    <p class="lead">{lead}</p>
    {f'<ul class="toc" aria-label="Na tej stronie">{t}</ul>' if t else ''}
  </div>
</section>'''

CTA = '''<section class="cta" aria-labelledby="cta-t">
  <div class="container">
    <div><h2 id="cta-t">Wesprzyj to, co robimy w Siechnicach</h2><p>Działamy społecznie i nie prowadzimy działalności gospodarczej. Darowizny idą na sprzęt, nagrody, hale i materiały do zajęć.</p></div>
    <div class="actions"><a class="btn" href="wesprzyj.html">Przekaż darowiznę</a><a class="btn btn--quiet" href="o-nas.html#dolacz">Dołącz do nas</a></div>
  </div>
</section>'''

# Pasek "Wspierają nas" na stronie głównej. Logo: plik w images/sponsorzy/ (np. klimat-ok.png).
# Gdy pliku nie ma, w kafelku jest nazwa.
import os as _os
SPONSORS = [
    ("Gmina Siechnice", "gmina-siechnice", "https://www.siechnice.gmina.pl/", True),
    ("Powiat Wrocławski", "powiat-wroclawski", "https://www.powiatwroclawski.pl/"),
    ("Klimat OK", "klimat-ok", ""),
    ("Mokry Nos Studio", "mokry-nos-studio", ""),
    ("PS Nieruchomości", "ps-nieruchomosci", ""),
    ("Szkoła Tenisa Avo Tenis", "avo-tenis", ""),
    ("PomagaMY", "pomagamy", ""),
]
PARTNERS = ["Rada Mieszkańców Siechnic", "Młodzieżowa Rada Gminy Siechnice", "Rada Seniorów Gminy Siechnice", "Rada Sportu Gminy Siechnice", "Rada ds. Osób z Niepełnosprawnościami", "CUS Siechnice", "OSP Siechnice"]
def sponsors_bar():
    items = []
    for name, slug, url, *cap in SPONSORS:
        logo = next((f"images/sponsorzy/{slug}.{e}" for e in ("svg", "png", "webp", "jpg") if _os.path.exists(f"images/sponsorzy/{slug}.{e}")), "")
        # cap=True: herb bez napisu, więc pod logo dodajemy nazwę
        inner = (f'<img src="{logo}" alt="{"" if cap else name}" loading="lazy">' + (f'<span class="sponsor__cap">{name}</span>' if cap else "")) if logo else f'<span class="sponsor__name">{name}</span>'
        tag = f'<a class="sponsor" href="{url}" rel="noopener">{inner}</a>' if url else f'<span class="sponsor">{inner}</span>'
        items.append(f"<li>{tag}</li>")
    return f'''<section class="sponsors" aria-labelledby="sp-t">
  <div class="container">
    <h2 id="sp-t" class="sponsors__title">Wspierają nas</h2>
    <ul class="sponsors__list">{"".join(items)}</ul>
    <p class="sponsors__partners"><b>Współpracujemy z:</b> {", ".join(PARTNERS)}.</p>
  </div>
</section>'''

def fig(src, w, h, alt, cap="", cls="", pos=""):
    st = f' style="object-position: {pos}"' if pos else ''
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<li class="{cls}"><figure><div class="frame"><img src="images/{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy"{st}></div>{c}</figure></li>'

# ---------- dane wspólne ----------
UPCOMING = [
    ("Cały sezon", "2026/2027", "Treningi siatkówki dla dzieci i młodzieży",
     [f'Siechnice, Kotowice i Święta Katarzyna, grupy dla klas 1–4 i 5–8. Pierwszy tydzień treningów jest bezpłatny, umowę przynosisz dopiero na drugie zajęcia. O przyjęciu decyduje kolejność zgłoszeń: <a href="{FORM}" rel="noopener">formularz zapisów</a> (lokalizacje, dni, godziny, cennik).'], None),
    ("Po Nowym Roku", "2027", "Kolejny turniej siatkówki dla młodzieży",
     [f'Po listopadowym turnieju z Młodzieżową Radą Gminy obiecaliśmy następny. Datę ogłosimy na <a href="{FB}" rel="noopener">naszym profilu</a>.'], None),
    ("20–21 marca", "2027", "Twardogóra Volley Camp",
     ["Weekend z siatkówką dla klas 5–8: wyjazd pociągiem z Siechnic w sobotę o 7:49, nocleg, wyżywienie, około 8 godzin treningów z mini turniejem, ubezpieczenie NNW, powrót w niedzielę wieczorem. Koszt 350 zł, zaliczka 150 zł.",
      "Zapisy trwały do 18 grudnia 2026. O wolne miejsca pytaj: Kamil Piwowarski, <a href='tel:+48661455403'>661 455 403</a>.", '<a class="more" href="aktualnosci.html#w-twardogora-camp-2027">Więcej w Aktualnościach</a>'], None),
]
PAST = [
    ("22 listopada", "2026", "II Mikołajkowy Turniej Piłki Siatkowej", ["Turniej OPEN w Siechnicach, 10 drużyn. Całe wpisowe zostało przeznaczone na cele charytatywne: leczenie i rehabilitację jednego z naszych kolegów, pomoc dzieciom z gminy i wsparcie seniorów.", '<a class="more" href="aktualnosci.html#w-mikolajki-2026">Relacja i zdjęcia</a>'], ["Thunders", "Będzie Bolało", "Technicy", "MKS"]),
    ("21 listopada", "2026", "II Turniej Siatkówki dla dzieci i młodzieży", ["Z Młodzieżową Radą Gminy Siechnice w hali SP2: 21 drużyn, ponad 60 młodych zawodników w 4 kategoriach wiekowych i chwilami ponad 100 osób na hali.", '<a class="more" href="aktualnosci.html#w-turniej-mlodziez-2026">Relacja i zdjęcia</a>'], None),
    ("Piknik RMS", "2026", "Targi organizacji pozarządowych", ["Pokazaliśmy nasze działania na pikniku Rady Mieszkańców Siechnic, razem ze Szkołą Tenisa Avo Tenis.", '<a class="more" href="aktualnosci.html#w-piknik-rms-2026">Relacja i zdjęcia</a>'], None),
    ("15 sierpnia", "2026", "Turniej siatkówki plażowej dwójek", ["Mecze do dwóch wygranych setów. Każdy uczestnik dostał pamiątkowy medal, wodę i grill.", '<a class="more" href="aktualnosci.html#w-plaza-2026-08">Relacja i zdjęcia</a>'], None),
    ("18 lipca", "2026", "Pokaz technik survivalowych i szkolenie bushcraftowe", ["Sześć godzin w lasach wokół Siechnic dla dzieci i dorosłych: schronienia, biwakowanie, pozyskiwanie wody, rozpalanie ognia.", '<a class="more" href="aktualnosci.html#w-survival-2026">Relacja i zdjęcia</a>'], None),
    ("20 czerwca", "2026", "I Rowerowy Grądy Odrzańskie Tour", ["Rodzinny rajd z SP2 do Błękitnej Laguny, zajęcia o ekologii, pokaz pierwszej pomocy strażaków z OSP Siechnice i ognisko na mecie.", '<a class="more" href="aktualnosci.html#w-rajd-2026">Relacja i zdjęcia</a>'], None),
    ("7 czerwca", "2026", "Plażówka w Zębicach na Dzień Dziecka", ["Turniej trójek z LKS Szaluna Zębice. Zebraliśmy 500 zł dla Kreatywnych z SP2 w Siechnicach.", '<a class="more" href="aktualnosci.html#w-plaza-dzien-dziecka-2026">Relacja i zdjęcia</a>'], ["Kraken", "Wychowani na błędach przeciwnika", "Sandmeni"]),
    ("26 kwietnia", "2026", "Integracyjny Turniej Piłki Siatkowej Powiatu Wrocławskiego", ["Grupy damskie i mieszane w hali SP2 w Siechnicach, mecz pokazowy juniorów i kurs samoobrony dla kobiet. Projekt współfinansowany przez Powiat Wrocławski.", '<a class="more" href="aktualnosci.html#w-powiat-2026">Relacja i zdjęcia</a>'], None),
    ("6 września", "2025", "III Turniej Siatkówki Plażowej", ["Rekordowe 9 drużyn na pikniku Rady Mieszkańców Siechnic, mimo deszczu na starcie.", '<a class="more" href="aktualnosci.html#w-plaza-2025">Relacja i zdjęcia</a>'], ["Kraken", "Nietoperze", "Piaskowe Tygrysy"]),
    ("2024", "", "Pierwsze projekty z gminą", ["Kurs tenisa stołowego z trenerem, tenis ziemny na hali, zajęcia z dietetykiem, wycieczka zabytkowym tramwajem i zbiórka dla Oławskiego Przytuliska dla Zwierząt.", '<a class="more" href="aktualnosci.html#w-projekty-2024">Relacja i zdjęcia</a>'], None),
]
PLANS = [
    ("2027–2028", "", "Rozwój siatkówki w gminie Siechnice", ["Więcej grup treningowych i turniejów w Siechnicach, Radwanicach, Świętej Katarzynie i Żernikach Wrocławskich. Zgłoszony pomysł grantowy, 50 000 zł."], None),
    ("2027–2028", "", "Integracja seniorów i osób z niepełnosprawnościami", ["Wspólne zajęcia i spotkania, które przeciwdziałają wykluczeniu. Zgłoszony pomysł grantowy, 50 000 zł."], None),
    ("2027–2028", "", "Sporty rakietowe", ["Rozwój infrastruktury i popularyzacja tenisa w gminie. Zgłoszony pomysł grantowy, 50 000 zł."], None),
    ("Budżet obywatelski", "", "Dwa projekty dla Siechnic", ["Zgłosiliśmy dwa projekty do budżetu obywatelskiego Siechnic. Masz pomysł albo chcesz współprowadzić projekt? <a href=\"o-nas.html#kontakt\">Napisz do nas</a>."], None),
]
def rows(data):
    out = []
    for when, yr, h, ps, pod in data:
        y = f"<small>{yr}</small>" if yr else ""
        more = [x for x in ps if 'class="more"' in x]
        p = "".join(f"<p>{x}</p>" for x in ps if x not in more)
        po = ('<ol class="podium">' + "".join(f"<li><b>{i+1}.</b>{n}</li>" for i, n in enumerate(pod)) + "</ol>") if pod else ""
        mo = "".join(f'<p class="rows-more">{x}</p>' for x in more)
        out.append(f'<li><span class="when">{when}{y}</span><h3>{h}</h3>{p}{po}{mo}</li>')
    return '<ul class="rows">' + "".join(out) + "</ul>"

# Kolor obszaru (c1-c5, barwy z logo): c1 sport w hali, c2 seniorzy, c3 na świeżym powietrzu i zwierzęta, c4 bezpieczeństwo, c5 edukacja.
# Te same kolory mają aktualności: pole "area" w posts.json i mapa AREAS w posts.js.
PROJ = [
    ("siatkowka", "Siatkówka", "c1", "trening.jpg", 800, 1200, "Dziewczynka z warkoczykami trzyma piłkę na treningu", "Treningi dzieci w koszulkach stowarzyszenia.",
     "Nasz największy projekt: siatkówka w Siechnicach i okolicznych miejscowościach powiatu wrocławskiego. Treningi dla dzieci i młodzieży, granie dla dorosłych i turnieje przez cały rok.",
     ["Treningi dla klas 1–4 i 5–8 w Siechnicach, Kotowicach i Świętej Katarzynie. Pierwszy tydzień za darmo.",
      "Amatorskie granie dla dorosłych w Siechnicach, Radwanicach, Świętej Katarzynie i Żernikach Wrocławskich.",
      "Turnieje halowe i plażowe, w tym charytatywny Mikołajkowy Turniej i turnieje dzieci i młodzieży z Młodzieżową Radą Gminy.",
      "Wyjazdy, np. Twardogóra Volley Camp w marcu 2027."],
     f'<a class="btn" href="{FORM}" rel="noopener">Zapisz dziecko</a>', "50% 8%"),
    ("tenis", "Tenis stołowy i ziemny", "c1", "tenis-stolowy.jpg", 1200, 800, "Trenerka pokazuje chłopcu chwyt rakietki", "Kurs tenisa stołowego z trenerem.",
     "Wykorzystujemy stoły i sale, które już są w szkołach, i walczymy o lepsze korty w gminie.",
     ["Kurs z trenerem z podstaw tenisa stołowego dla dzieci i młodzieży w szkołach podstawowych w Siechnicach.",
      "Regularne gry w tenisa stołowego w Siechnicach.",
      "Tenis ziemny na hali w sezonie jesiennym i odnowione korty z ławkami i taśmami.",
      "Współpraca ze Szkołą Tenisa Avo Tenis."], "", ""),
    ("seniorzy", "Seniorzy", "c2", "seniorzy.jpg", 1200, 900, "Seniorzy przy ławkach w sali lekcyjnej", "Zajęcia w szkole w Świętej Katarzynie.",
     "Projekt „Z energią w jesień życia”: angielski i taniec dla seniorów, z Radą Seniorów Gminy Siechnice.",
     ["Dwie grupy we wtorki: zaawansowana o 16:10 i podstawowa o 17:15.",
      "Zajęcia w Publicznej Szkole Podstawowej w Świętej Katarzynie, ul. Główna 94.",
      "Zapisy: Elżbieta Świech, 603 515 013.",
      "Projekt współfinansowany przez Gminę Siechnice."], "", ""),
    ("bezpieczenstwo", "Bezpieczeństwo", "c4", "survival.jpg", 1200, 900, "Uczestnicy szkolenia na kocach w lesie", "Szkolenie bushcraftowe, lipiec 2026.",
     "Uczymy samodzielności i reagowania w kryzysie, od lasu po pierwszą pomoc.",
     ["Pokaz technik survivalowych i szkolenie bushcraftowe: schronienia, biwakowanie, woda, ogień.",
      "Pokazy ratownictwa i pierwszej pomocy z OSP Siechnice.",
      "Cykl zajęć z bezpieczeństwa publicznego, w tym podstawy budowy i bezpiecznego posługiwania się bronią.",
      "Kurs samoobrony dla kobiet przy turnieju powiatowym."], "", ""),
    ("edukacja", "Zdrowie i edukacja", "c5", "dietetyk.jpg", 1200, 936, "Uczniowie przygotowują zdrowe przekąski na warsztatach", "Zajęcia z dietetykiem.",
     "Lekcje, które dzieci zapamiętują, bo coś na nich robią.",
     ["„Jedz zdrowo i żyj pełnią życia”: wykłady i warsztaty z dietetykiem dla klas 6–8, z CUS Siechnice.",
      "Wycieczka do zajezdni MPK Wrocław i przejazd zabytkowym tramwajem z historykiem.",
      "„Ciekawa lekcja historii”: spotkanie z numizmatykiem o historii pieniądza.",
      "„Dzika łąka”: warsztaty plastyczne z odciskami roślin w gipsie i betonie."], "", ""),
    ("rekreacja", "Rower i bieganie", "c3", "rajd-postoj.jpg", 1200, 900, "Uczestnicy rajdu rowerowego, dzieci i dorośli w kaskach, na postoju na łące nad stawem", "Postój na rajdzie rowerowym.",
     "Ruch dla całych rodzin, bez wyników i klasyfikacji.",
     ["I Rowerowy Grądy Odrzańskie Tour: około 13 km z SP2 do Błękitnej Laguny, ognisko na mecie.",
      "Zajęcia o ekologii z organizacją Rodzice dla Klimatu i pokaz strażaków.",
      "Wspólne bieganie na parkrunie."], "", ""),
    ("zwierzeta", "Pomoc zwierzętom", "c3", "zbiorka.jpg", 1084, 1200, "Wolontariusze i dzieci przy zebranych darach", "Zbiórka dla Oławskiego Przytuliska dla Zwierząt.",
     "Z mieszkańcami Siechnic i Radwanic zebraliśmy pełny bus darów dla Oławskiego Przytuliska dla Zwierząt.",
     ["Zbieramy karmę mokrą dla psów i kotów, czyste koce, ręczniki, podkłady higieniczne i żwirek.",
      "Udostępniamy ogłoszenia adopcyjne zaprzyjaźnionych fundacji, na przykład 4 Łapy Wrocławia.",
      "Każdą nową zbiórkę ogłaszamy na naszym profilu."], f'<a class="btn btn--quiet" href="{FB}" rel="noopener">Profil na Facebooku</a>', ""),
]

# ---------- START ----------
cards = "".join(f'<li class="card {c}"><a href="projekty.html#{i}"><div class="frame"><img src="images/{img}" width="{w}" height="{h}" alt="{alt}" loading="lazy"{f" style=\"object-position: {pos}\"" if pos else ""}></div><h3>{t}</h3><p>{lead}</p><span class="more">Więcej o projekcie</span></a></li>'
                for i, t, c, img, w, h, alt, cap, lead, pts, btn, pos in PROJ)
index = f'''
  <section class="hero" aria-labelledby="hero-title">
    <div class="container">
      <div class="hero__text">
        <h1 id="hero-title">Poruszamy Siechnice</h1>
        <p class="lead">Stowarzyszenie Aktywni Siechnice to organizacja pozarządowa z gminy Siechnice w powiecie wrocławskim, działa od grudnia 2023 r. Prowadzimy siatkówkę dla dzieci, młodzieży i dorosłych, tenis stołowy, zajęcia dla seniorów i szkolenia z bezpieczeństwa. Pracujemy też na rzecz osób z niepełnosprawnościami. Wszystko społecznie, dzięki gminie, powiatowi, lokalnym firmom i darczyńcom.</p>
        <div class="hero__actions">
          <a class="btn" href="{FORM}" rel="noopener">Zapisz dziecko na siatkówkę</a>
          <a class="btn btn--quiet" href="wesprzyj.html">Przekaż darowiznę</a>
        </div>
        <ul class="facts">
          <li><b>ok. 800</b>osób wzięło udział w naszych aktywnościach w 2026 roku</li>
          <li><b>4</b>miejscowości gminy, w których regularnie prowadzimy aktywności (w 2027 r. +2)</li>
          <li><b>21</b>drużyn na turnieju dzieci i młodzieży w listopadzie</li>
          <li><b>ok. 30</b>członków stowarzyszenia i wolontariuszy wzięło udział w obsłudze wydarzeń w 2026 roku</li>
        </ul>
      </div>
      <figure class="photo">
        <div data-slot="hero" data-alt="Dwoje dzieci w koszulkach Aktywnych Siechnic ściska się na hali">
          <img src="images/hero.jpg" sizes="(min-width: 60rem) 55vw, 100vw" width="1066" height="1600" alt="Dziewczynka i chłopiec w kolorowych koszulkach Aktywnych Siechnic ściskają się po meczu na hali" style="object-position: 50% 5%" fetchpriority="high">
        </div>
        <figcaption>Turniej dzieci i młodzieży z Młodzieżową Radą Gminy Siechnice, 21 listopada 2026.</figcaption>
      </figure>
    </div>
  </section>

  <section class="section" aria-labelledby="co-t">
    <div class="container">
      <div class="head opens">
        <h2 id="co-t">Co robimy</h2>
        <p class="lead">Siedem obszarów, jedna zasada: ma być blisko i dla każdego. <a href="projekty.html">Wszystkie projekty</a></p>
      </div>
      <ul class="cards cards--areas">{cards}</ul>
    </div>
  </section>

  <section class="section--l" aria-labelledby="akt-t" data-news-section hidden>
    <div class="container">
      <div class="head opens">
        <h2 id="akt-t">Aktualności</h2>
        <p class="lead"><a href="aktualnosci.html">Wszystkie aktualności</a></p>
      </div>
      <p class="news-status" data-news-status role="status" hidden></p>
      <ul class="cards news-cards" id="news-latest"></ul>
    </div>
  </section>

{sponsors_bar()}
{CTA}'''
page("index.html", "Aktywni Siechnice: stowarzyszenie i siatkówka w Siechnicach",
     "Aktywni Siechnice to stowarzyszenie (NGO) z gminy Siechnice w powiecie wrocławskim: siatkówka dla dzieci, młodzieży i dorosłych, turnieje, tenis, zajęcia dla seniorów i zbiórki.",
     index, extra_js='<script src="posts.js"></script>', ld=ORG_LD, search="Strona stowarzyszenia z Siechnic z menu i podstronami: o nas, projekty, wydarzenia, aktualności, galeria i darowizny. Redakcja dodaje wpisy ze zdjęciami w panelu redakcji, a nowe aktualności i zapowiedzi pojawiają się na stronie głównej i w wydarzeniach. Odwiedzający czyta o treningach siatkówki dla dzieci, turniejach, tenisie, angielskim dla seniorów, szkoleniach z bezpieczeństwa i zbiórkach dla zwierząt, sprawdza terminy, poznaje zarząd i zasady członkostwa, a przy darowiźnie kopiuje tytuł przelewu. Magazynowy wygląd: zwężone nagłówki, jasny papier, czarne linie, kolorowy pasek z logo i zdjęcia z turniejów.")

# ---------- O NAS ----------
GOALS = [
    ("Sport dla wszystkich", "Upowszechnianie kultury fizycznej i aktywizacja sportowa jak najszerszej grupy osób."),
    ("Zdrowie i pierwsza pomoc", "Ochrona i promocja zdrowia, praktyczne udzielanie pierwszej pomocy."),
    ("Turystyka i krajoznawstwo", "Turystyka piesza, rowerowa i górska, edukacja krajoznawcza Dolnego Śląska."),
    ("Bezpieczeństwo publiczne", "Działania na rzecz poprawy bezpieczeństwa mieszkańców."),
    ("Integracja i włączanie", "Działania na rzecz osób z niepełnosprawnością, seniorów, rodzin i przeciw wykluczeniu."),
    ("Ekologia i zwierzęta", "Ochrona zwierząt, przyrody i dziedzictwa przyrodniczego."),
    ("Społeczeństwo obywatelskie", "Kształcenie postaw obywatelskich i wspieranie lokalnej demokracji."),
    ("Rozwój gminy Siechnice", "Promocja gminy i regionu, współpraca z organizacjami i społecznościami lokalnymi."),
]
goals = "".join(f"<li><b>{a}</b>{b}</li>" for a, b in GOALS)
onas = head("O nas", "O nas", "Sąsiedzi z gminy Siechnice, którzy po pracy organizują treningi, turnieje i zajęcia dla innych.",
            [("kim-jestesmy", "Kim jesteśmy"), ("cele", "Cele"), ("zarzad", "Zarząd"), ("dolacz", "Jak dołączyć"), ("kontakt", "Kontakt")]) + f'''
  <section class="section" id="kim-jestesmy" aria-labelledby="kj-t">
    <div class="container split2">
      <div>
        <div class="head opens" style="grid-template-columns: minmax(0,1fr)"><h2 id="kj-t">Kim jesteśmy</h2></div>
        <p class="lead" style="color: var(--color-ink)">Stowarzyszenie Aktywni Siechnice powstało w grudniu 2023 r. Zaczęliśmy od tenisa i zajęć w szkołach, dziś najwięcej osób przyciąga do nas siatkówka.</p>
        <p class="note" style="color: var(--color-ink-2)">Działamy na podstawie regulaminu stowarzyszenia zwykłego z 9 grudnia 2023 r. i ustawy Prawo o stowarzyszeniach. Pracujemy społecznie, korzystamy z pomocy wolontariuszy i nie prowadzimy działalności gospodarczej. Utrzymujemy się ze składek członkowskich, darowizn i dotacji, a cały majątek służy wyłącznie celom stowarzyszenia.</p>
        <p class="note" style="color: var(--color-ink-2)">Działamy na terenie całej Polski, ale przede wszystkim w mieście i gminie Siechnice: w Siechnicach, Radwanicach, Kotowicach, Świętej Katarzynie i Żernikach Wrocławskich.</p>
      </div>
      <div class="kj-photos">
        <figure class="photo kj-main"><div class="frame"><img src="images/kim-jestesmy-zespol.jpg" width="1200" height="800" alt="Członkowie Stowarzyszenia Aktywni Siechnice w białych koszulkach obok logo stowarzyszenia" loading="lazy"></div><figcaption>Nasz zespół.</figcaption></figure>
        <ul class="kj-thumbs">
          <li><img src="images/kim-jestesmy-namiot.jpg" width="1200" height="900" alt="Członkowie stowarzyszenia przed namiotem Aktywni Siechnice z hasłem Razem tworzymy aktywną gminę" loading="lazy"></li>
          <li><img src="images/kim-jestesmy-balony.jpg" width="1200" height="800" alt="Członkowie stowarzyszenia z balonami Aktywni Siechnice przy stoisku" loading="lazy"></li>
          <li><img src="images/kim-jestesmy-spotkanie.jpg" width="720" height="540" alt="Spotkanie członków stowarzyszenia przy stole w kawiarni" loading="lazy"></li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section--l" id="cele" aria-labelledby="cele-t">
    <div class="container">
      <div class="head opens"><h2 id="cele-t">Nasze cele</h2><p class="lead">Skrót celów z § 4 regulaminu. Pełny tekst regulaminu wyślemy na prośbę mailową.</p></div>
      <ul class="goals">{goals}</ul>
    </div>
  </section>

  <section class="section--l" id="zarzad" aria-labelledby="z-t">
    <div class="container">
      <div class="head opens"><h2 id="z-t">Zarząd</h2><p class="lead">Pięć osób, wszystkie działają społecznie.</p></div>
      <table class="team">
        <thead><tr><th scope="col">Funkcja</th><th scope="col">Osoby</th></tr></thead>
        <tbody>
          <tr><td>Prezes</td><td>Kamil Piwowarski</td></tr>
          <tr><td>Zarząd</td><td>Agnieszka Kmiecik<br>Iga Sandomierska<br>Mateusz Niczypor<br>Wojciech Kaczkowski<small class="team__note">Zarząd liczy od 3 do 7 osób wybieranych przez Zebranie Członków na dwuletnią kadencję.</small></td></tr>
          <tr><td>Prowadzący zajęcia</td><td>Trenerzy siatkówki i tenisa, prowadzący lekcje angielskiego dla seniorów i warsztaty. Koordynatorzy grup dla dorosłych.</td></tr>
          <tr><td>Wolontariusze</td><td>Każdy, kto chce pomóc przy turniejach i zbiórkach.</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section class="section--l join" id="dolacz" aria-labelledby="d-t">
    <div class="container">
      <div class="head opens"><h2 id="d-t">Jak dołączyć</h2><p class="lead">Trzy drogi, zależnie od tego, ile czasu masz.</p></div>
      <ol>
        <li><b>Członek zwyczajny.</b> Osoba z pełną zdolnością do czynności prawnych, która popiera cele stowarzyszenia. Składa pisemną deklarację, a zarząd decyduje o przyjęciu w ciągu 14 dni. Po opłaceniu składek może wybierać i być wybierana do władz.</li>
        <li><b>Członek wspierający.</b> Osoba, która chce pomagać finansowo lub rzeczowo. Składa pisemną deklarację przystąpienia i płacenia składek.</li>
        <li><b>Wolontariusz.</b> Bez deklaracji: wystarczy napisać lub zadzwonić i przyjść pomóc przy turnieju albo zbiórce.</li>
      </ol>
      <p class="note">Deklarację członkowską wyślemy mailem. Napisz na <a href="mailto:aktywnisiechnice@gmail.com">aktywnisiechnice@gmail.com</a>.</p>
    </div>
  </section>

  <section class="section--l" id="kontakt" aria-labelledby="k-t">
    <div class="container">
      <div class="head opens"><h2 id="k-t">Kontakt i dane</h2><p class="lead">Napisz, zadzwoń albo odezwij się na <a href="{FB}" rel="noopener">Facebooku</a>.</p></div>
      <dl class="contact">
        <div><dt>E-mail</dt><dd><a href="mailto:aktywnisiechnice@gmail.com">aktywnisiechnice@gmail.com</a></dd></div>
        <div><dt>Telefon</dt><dd><a href="tel:+48661455403">661 455 403</a> (Kamil Piwowarski)</dd></div>
        <div><dt>Adres</dt><dd>ul. Sportowa 2A/4, 55-011 Siechnice</dd></div>
        <div><dt>Ewidencja</dt><dd>Stowarzyszenie zwykłe, poz. 100 w ewidencji Starosty Powiatu Wrocławskiego, wpis 13.12.2023</dd></div>
        <div><dt>NIP</dt><dd>896-163-32-13</dd></div>
        <div><dt>Konto</dt><dd>66 2530 0008 2041 1080 1492 0001</dd></div>
      </dl>
    </div>
  </section>
{CTA}'''
page("o-nas.html", "O nas: stowarzyszenie Aktywni Siechnice (NGO z gminy Siechnice)", "Stowarzyszenie Aktywni Siechnice: organizacja pozarządowa z gminy Siechnice w powiecie wrocławskim. Kim jesteśmy, cele, zarząd, członkostwo i kontakt.", onas, ld=ORG_LD)

# ---------- PROJEKTY ----------
feats = []
# Wstęp tylko na stronie Co robimy (karta na stronie głównej zostaje krótka).
PROJ_INTRO = {"siatkowka": ["Od około 5 lat organizujemy gry w siatkówkę na terenie gminy. Mamy grupy na różnych poziomach w różnych lokalizacjach: Siechnice, Radwanice, Święta Katarzyna i Żerniki Wrocławskie.",
    "Od około 2 lat prowadzimy także treningi dzieci i młodzieży w Siechnicach, Kotowicach i Świętej Katarzynie. Wiosną 2027 r. startujemy z kolejnymi grupami w Radwanicach, Świętej Katarzynie i Siechnicach."]}
# Na stronie Co robimy inny akapit niż na karcie na stronie głównej.
PROJ_LEAD = {"siatkowka": "Organizujemy także kilka turniejów rocznie: plażowe, halowe oraz dla dzieci i młodzieży."}
for i, t, c, img, w, h, alt, cap, lead, pts, btn, pos in PROJ:
    intro = "".join(f'<p class="lead">{x}</p>' for x in PROJ_INTRO.get(i, []))
    lead = PROJ_LEAD.get(i, lead)
    st = f' style="object-position: {pos}"' if pos else ''
    li = "".join(f"<li>{p}</li>" for p in pts)
    b = f"<p>{btn}</p>" if btn else ""
    feats.append(f'<section class="feature {c}" id="{i}" aria-labelledby="{i}-t"><figure><div class="frame"><img src="images/{img}" width="{w}" height="{h}" alt="{alt}" loading="lazy"{st}></div><figcaption>{cap}</figcaption></figure><div class="feature__text"><h2 id="{i}-t">{t}</h2>{intro}<p class="lead">{lead}</p><ul>{li}</ul>{b}</div></section>')
proj = head("Co robimy", "Co robimy", "Prowadzimy wszystko pro bono, po kosztach, z dofinansowaniem od gminy, powiatu, lokalnych firm oraz prywatnych darczyńców.",
            [(p[0], p[1]) for p in PROJ]) + f'''
  <div class="container">{"".join(feats)}</div>
{CTA}'''
page("projekty.html", "Siatkówka w Siechnicach i inne zajęcia: Aktywni Siechnice", "Siatkówka w Siechnicach i powiecie wrocławskim: treningi dla dzieci i młodzieży, granie dla dorosłych, turnieje. Do tego tenis, zajęcia dla seniorów, bezpieczeństwo i edukacja.", proj)

# ---------- WYDARZENIA ----------
wyd = head("Wydarzenia", "Wydarzenia", "Co przed nami, co za nami i nad czym pracujemy.",
           [("nadchodzace", "Nadchodzące"), ("minione", "Minione"), ("plany", "Plany na 2027–2028")]) + f'''
  <section class="section" id="nadchodzace" aria-labelledby="n-t">
    <div class="container">
      <div class="head opens"><h2 id="n-t">Nadchodzące</h2><p class="lead">Nowe terminy ogłaszamy najpierw na <a href="{FB}" rel="noopener">Facebooku</a>.</p></div>
      <div class="split2"><div><ul class="rows" id="news-upcoming" hidden></ul>{rows(UPCOMING)}</div><figure class="photo"><div class="frame"><img src="images/g-zagrywka.jpg" width="800" height="1200" alt="Chłopiec zagrywa piłkę na treningu" loading="lazy"></div><figcaption>Treningi trwają cały sezon.</figcaption></figure></div>
    </div>
  </section>
  <section class="section--l" id="minione" aria-labelledby="m-t">
    <div class="container">
      <div class="head opens"><h2 id="m-t">Minione</h2><p class="lead">Od pierwszych projektów w 2024 r. do listopadowych turniejów.</p></div>
      {rows(PAST)}
    </div>
  </section>
  <section class="section--l" id="plany" aria-labelledby="p-t">
    <div class="container">
      <div class="head opens"><h2 id="p-t">Plany na 2027–2028</h2><p class="lead">Pomysły zgłoszone do grantów i budżetu obywatelskiego.</p></div>
      {rows(PLANS)}
    </div>
  </section>
{CTA}'''
page("wydarzenia.html", "Wydarzenia i turnieje siatkówki w Siechnicach: Aktywni Siechnice", "Turnieje siatkówki halowej i plażowej w Siechnicach i powiecie wrocławskim, treningi, rajdy i szkolenia Stowarzyszenia Aktywni Siechnice.", wyd, extra_js='<script src="posts.js"></script>')

# ---------- GALERIA ----------
gal = head("Galeria", "Galeria", f'Wybrane kadry z hali, plaży i zajęć. Pełne fotorelacje są na <a href="{FB}" rel="noopener">Facebooku</a>.',
           [("hala", "Turnieje w hali"), ("plaza", "Siatkówka plażowa"), ("zajecia", "Zajęcia i wyjazdy")]) + f'''
  <section class="section" id="hala" aria-labelledby="h-t">
    <div class="container">
      <div class="head opens"><h2 id="h-t">Turnieje w hali</h2><p class="lead">Turniej dzieci i młodzieży i II Mikołajkowy Turniej, listopad 2026.</p></div>
      <ul class="gal">
        {fig("turniej-mlodziezowy.jpg",1200,800,"Uczestnicy turnieju dzieci i młodzieży na wspólnym zdjęciu w hali","<b>Turniej dzieci i młodzieży.</b> 21 drużyn i ich kibice.","is-wide")}
        {fig("hero.jpg",1066,1600,"Dzieci w koszulkach stowarzyszenia ściskają się po meczu","<b>Po meczu.</b>","tall","50% 5%")}
        {fig("g-zawodnik.jpg",800,1200,"Chłopiec z numerem 47 na koszulce stowarzyszenia","<b>Numer 47.</b>","tall","50% 25%")}
        {fig("g-przyjecie.jpg",800,1200,"Dziewczynka w gotowości do przyjęcia piłki","<b>W gotowości.</b>","tall","50% 30%")}
        {fig("mlodziez.jpg",800,1200,"Chłopiec wyskakuje do piłki przy siatce","<b>Atak.</b>","tall","50% 30%")}
        {fig("g-podium.jpg",1200,1200,"Młodzi zawodnicy z medalami","<b>Medale.</b>","","50% 0%")}
        {fig("g-dyplomy.jpg",1200,800,"Organizatorzy wręczają dyplomy dzieciom","<b>Dyplomy dla drużyn.</b>")}
        {fig("g-radosc.jpg",1200,800,"Siatkarze przybijają piątki","<b>Mikołajkowy Turniej, 22.11.</b>")}
        {fig("mikolajki-fairplay.jpg",1200,800,"Zawodnicy w czarnych koszulkach podają ręce rywalom po meczu","<b>Podziękowania po meczu.</b>")}
        {fig("mikolajki-sedzia.jpg",800,1200,"Uśmiechnięty sędzia na podeście przy siatce, w tle siatka z napisem Gmina Siechnice","<b>Sędzia turnieju.</b>","","50% 55%")}
        {fig("mikolajki-piatki.jpg",1200,800,"Drużyna w niebiesko-białych koszulkach przybija piątki","<b>Piątka dla drużyny.</b>")}
      </ul>
    </div>
  </section>
  <section class="section--l" id="plaza" aria-labelledby="pl-t">
    <div class="container">
      <div class="head opens"><h2 id="pl-t">Siatkówka plażowa</h2><p class="lead">Turnieje na pikniku Rady Mieszkańców i letnie turnieje dwójek.</p></div>
      <ul class="gal">
        {fig("plaza-2025.jpg",1200,800,"Uczestnicy turnieju plażowego na wspólnym zdjęciu","<b>III Turniej Plażowy, wrzesień 2025.</b>")}
        {fig("g-plaza-duo.jpg",1200,800,"Dwóch siatkarzy z piłkami przy siatce","<b>Wrzesień 2025.</b>")}
        {fig("plaza-2026.jpg",1200,900,"Drużyny turnieju plażowego w słońcu","<b>Sierpień 2026.</b>")}
        {fig("g-plaza-2026b.jpg",1200,800,"Uczestnicy turnieju plażowego machają do zdjęcia","<b>Turniej dwójek.</b>")}
      </ul>
    </div>
  </section>
  <section class="section--l" id="zajecia" aria-labelledby="za-t">
    <div class="container">
      <div class="head opens"><h2 id="za-t">Zajęcia i wyjazdy</h2><p class="lead">Tenis, seniorzy, survival, rajd, wycieczki i zbiórki.</p></div>
      <ul class="gal">
        {fig("tenis-stolowy.jpg",1200,800,"Trenerka uczy chłopca tenisa stołowego","<b>Kurs tenisa stołowego.</b>")}
        {fig("seniorzy.jpg",1200,900,"Seniorzy na zajęciach z angielskiego","<b>Angielski dla seniorów.</b>")}
        {fig("survival.jpg",1200,900,"Uczestnicy szkolenia w lesie","<b>Bushcraft, lipiec 2026.</b>")}
        {fig("rajd.jpg",1200,900,"Start rajdu rowerowego przy szkole","<b>Start rajdu, czerwiec 2026.</b>")}
        {fig("tramwaj.jpg",1200,900,"Uczniowie przy tramwaju w zajezdni","<b>Wycieczka do zajezdni MPK.</b>")}
        {fig("dietetyk.jpg",1200,936,"Uczniowie na warsztatach z dietetykiem","<b>Zajęcia z dietetykiem.</b>")}
      </ul>
    </div>
  </section>
{CTA}'''
page("galeria.html", "Galeria: turnieje siatkówki i zajęcia w Siechnicach", "Zdjęcia z turniejów siatkówki w Siechnicach, zajęć i wyjazdów Stowarzyszenia Aktywni Siechnice.", gal)

# ---------- WESPRZYJ ----------
give = head("Wesprzyj", "Wesprzyj nas", "Wybierz projekt, a przygotujemy tytuł przelewu.") + '''
  <section class="give" id="wesprzyj" aria-labelledby="wesprzyj-title">
    <div class="container give__grid">
      <div class="give__intro">
        <h2 id="wesprzyj-title">Darowizna przelewem lub BLIKIEM</h2>
        <p class="lead">Darowizny idą na sprzęt, nagrody, wynajem hal i materiały do zajęć. Zarząd i wolontariusze działają społecznie.</p>
      </div>
      <div>
        <fieldset>
          <legend>Na co przekazujesz darowiznę</legend>
          <div class="pick">
            <input type="radio" name="cel" id="cel-0" value="" checked><label for="cel-0">Tam, gdzie najbardziej trzeba</label>
            <input type="radio" name="cel" id="cel-1" value="sport"><label for="cel-1">Sport</label>
            <input type="radio" name="cel" id="cel-2" value="angielski dla seniorów"><label for="cel-2">Angielski dla seniorów</label>
            <input type="radio" name="cel" id="cel-3" value="osoby z niepełnosprawnością"><label for="cel-3">Osoby z niepełnosprawnością</label>
            <input type="radio" name="cel" id="cel-4" value="bezpieczeństwo"><label for="cel-4">Bezpieczeństwo</label>
            <input type="radio" name="cel" id="cel-5" value="zbiórki dla zwierząt"><label for="cel-5">Zwierzęta</label>
          </div>
        </fieldset>
        <table class="spec">
          <tbody>
            <tr><th scope="row">Odbiorca</th><td><span class="spec__val">Stowarzyszenie Aktywni Siechnice</span><span class="spec__sub">ul. Sportowa 2A/4, 55-011 Siechnice</span></td></tr>
            <tr><th scope="row">Numer konta</th><td><div class="spec__row"><span class="spec__val" id="konto">66 2530 0008 2041 1080 1492 0001</span><button class="btn btn--quiet btn--small" type="button" id="kopiuj-konto">Kopiuj numer konta</button></div></td></tr>
            <tr><th scope="row">BLIK na telefon</th><td><div class="spec__row"><span class="spec__val" id="blik">789 847 843</span><button class="btn btn--quiet btn--small" type="button" id="kopiuj-blik">Kopiuj numer</button></div></td></tr>
            <tr><th scope="row">Tytuł przelewu</th><td><div class="spec__row"><output class="spec__val" id="tytul" for="cel-0 cel-1 cel-2 cel-3 cel-4 cel-5">Darowizna na cele statutowe</output><button class="btn btn--quiet btn--small" type="button" id="kopiuj">Kopiuj tytuł</button></div></td></tr>
          </tbody>
        </table>
        <p class="copy-status visually-hidden" id="kopiuj-status" aria-live="polite"></p>
      </div>
    </div>
  </section>
  <section class="section--l" aria-labelledby="inne-t">
    <div class="container">
      <div class="head opens"><h2 id="inne-t">Inne formy pomocy</h2><p class="lead">Nie tylko pieniądze.</p></div>
      <ul class="other-help">
        <li><h3>Wolontariat</h3><p>Pomóż przy turnieju, rajdzie albo zbiórce. Wystarczy telefon: <a href="tel:+48661455403">661 455 403</a>.</p></li>
        <li><h3>Członkostwo wspierające</h3><p>Regularne wsparcie finansowe lub rzeczowe. <a href="o-nas.html#dolacz">Jak dołączyć</a></p></li>
        <li><h3>Firmy</h3><p>Sponsoring nagród, koszulek i turniejów. Napisz: <a href="mailto:aktywnisiechnice@gmail.com">aktywnisiechnice@gmail.com</a>.</p></li>
      </ul>
    </div>
  </section>'''
GIVEJS = '''<script>
{
  const out = document.getElementById('tytul');
  document.querySelectorAll('input[name="cel"]').forEach((r) => r.addEventListener('change', () => {
    out.textContent = r.value ? 'Darowizna na cele statutowe: ' + r.value : 'Darowizna na cele statutowe';
  }));
  const status = document.getElementById('kopiuj-status');
  const copyBtn = (btnId, source) => {
    const btn = document.getElementById(btnId), label = btn.textContent;
    let timer;
    const fail = () => { status.classList.remove('visually-hidden'); status.textContent = 'Nie udało się skopiować. Zaznacz tekst i skopiuj go ręcznie.'; };
    btn.addEventListener('click', () => {
      if (!navigator.clipboard) { fail(); return; }
      navigator.clipboard.writeText(source.textContent).then(() => {
        status.classList.add('visually-hidden'); status.textContent = 'Skopiowano: ' + source.textContent;
        btn.textContent = 'Skopiowano'; clearTimeout(timer); timer = setTimeout(() => { btn.textContent = label; }, 2000);
      }, fail);
    });
  };
  copyBtn('kopiuj-konto', document.getElementById('konto'));
  copyBtn('kopiuj-blik', document.getElementById('blik'));
  copyBtn('kopiuj', out);
}
</script>'''
page("wesprzyj.html", "Wesprzyj stowarzyszenie Aktywni Siechnice", "Darowizna na Stowarzyszenie Aktywni Siechnice: numer konta, BLIK na telefon, tytuł przelewu i inne formy pomocy.", give, extra_js=GIVEJS)

# ---------- ZAPISY ----------
# Grupy dorosłych: nazwa, lista (dzień, miejscowość, godziny) i link przycisku Zapisy (pusty: bez przycisku).
from urllib.parse import quote as _q
ADULT_SIGN = lambda g: "mailto:aktywnisiechnice@gmail.com?subject=" + _q("Zapisy: " + g)
ADULT = [
    ("Grupa „Radwanicka”", [("Wtorek", "Radwanice", "20:30–22:00"), ("Czwartek", "Radwanice", "20:30–22:00"), ("Niedziela", "Siechnice", "19:00–21:30")], "https://137.74.42.28.nip.io/"),
    ("Grupa zaawansowana Siechnice", [("Czwartek", "Siechnice", "20:00–22:00"), ("Niedziela", "Siechnice", "19:00–21:00")], ""),
    ("Grupa Święta Katarzyna", [("Piątek", "Święta Katarzyna", "20:00–22:00")], ADULT_SIGN("Grupa Święta Katarzyna")),
]
# Treningi dzieci: miejscowość i lista (dzień, godziny, klasy).
KIDS = [
    ("Siechnice", [("Wtorek", "16:15–17:10", "5–8"), ("Środa", "15:20–16:15", "1–4"), ("Czwartek", "15:20–16:25", "5–8")]),
    ("Kotowice", [("Środa", "19:00–20:15", "5–8")]),
    ("Święta Katarzyna", [("Czwartek", "19:00–20:00", "5–8")]),
]
KIDS_GROUPS = '<div class="zapisy__groups">' + "".join(f'<div><div class="zapisy__gh"><h4>{n}</h4></div><ul>' + "".join(f'<li><b>{d}</b> {h}, klasy {k}</li>' for d, h, k in rows) + '</ul></div>' for n, rows in KIDS) + '</div>'
ADULT_GROUPS = '<div class="zapisy__groups">' + "".join(f'<div><div class="zapisy__gh"><h4>{n}</h4>' + (f'<a class="btn btn--small" href="{html.escape(u)}"{' rel="noopener"' if u.startswith("https://") else ''}>Zapisy</a>' if u else '') + '</div><ul>' + "".join(f'<li><b>{d}</b> {m}, {h}</li>' for d, m, h in rows) + '</ul></div>' for n, rows, u in ADULT) + '</div>'
ZAP = [
    ("dorosli", "Siatkówka dla dorosłych", "c1",
     ["Amatorskie granie w grupach na różnych poziomach: Siechnice, Radwanice, Święta Katarzyna i Żerniki Wrocławskie.",
      ADULT_GROUPS,
      'Żeby dołączyć, zadzwoń albo napisz: <a href="tel:+48661455403">661 455 403</a>, <a href="mailto:aktywnisiechnice@gmail.com">aktywnisiechnice@gmail.com</a>.'],
     ""),
    ("dzieci", "Siatkówka dla dzieci i młodzieży", "c1",
     ["Treningi w Siechnicach, Kotowicach i Świętej Katarzynie, w grupach dla klas 1–4 i 5–8. Wiosną 2027 r. startujemy z kolejnymi grupami w Radwanicach, Świętej Katarzynie i Siechnicach.",
      KIDS_GROUPS,
      "Pierwszy tydzień treningów jest bezpłatny, umowę przynosisz dopiero na drugie zajęcia. O przyjęciu decyduje kolejność zgłoszeń. W formularzu są lokalizacje, dni, godziny i cennik."],
     f'<a class="btn" href="{FORM}" rel="noopener">Formularz zapisów</a>'),
    ("seniorzy", "Seniorzy", "c2",
     ["Projekt „Z energią w jesień życia”: angielski i taniec. Dwie grupy we wtorki: zaawansowana o 16:10 i podstawowa o 17:15, w Publicznej Szkole Podstawowej w Świętej Katarzynie, ul. Główna 94.",
      "Zapisy: Elżbieta Świech, 603 515 013."],
     ""),
    ("turnieje", "Turnieje i wyjazdy", "c4",
     ["Zapisy na turnieje siatkówki halowej i plażowej oraz na wyjazdy, np. Twardogóra Volley Camp, ogłaszamy w Aktualnościach i na Facebooku."],
     f'<a class="btn btn--quiet" href="aktualnosci.html">Aktualności</a> <a class="btn btn--quiet" href="{FB}" rel="noopener">Facebook</a>'),
]
zap_items = "".join(f'<li id="{i}" class="{c}"><h3>{t}</h3>' + "".join(x if x.startswith("<") else f"<p>{x}</p>" for x in ps) + (f'<p class="zapisy__act">{b}</p>' if b else "") + "</li>" for i, t, c, ps, b in ZAP)
zap = head("Zapisy", "Zapisy", "Jak zapisać dziecko na treningi siatkówki, dołączyć do grupy dorosłych albo na zajęcia dla seniorów.",
           [(z[0], z[1]) for z in ZAP]) + f'''
  <section class="section" aria-label="Zajęcia i zapisy">
    <div class="container">
      <ul class="zapisy">{zap_items}</ul>
    </div>
  </section>
{CTA}'''
page("zapisy.html", "Zapisy na siatkówkę w Siechnicach: Aktywni Siechnice", "Zapisy na treningi siatkówki dla dzieci i młodzieży w Siechnicach, Kotowicach i Świętej Katarzynie, siatkówka dla dorosłych, zajęcia dla seniorów i turnieje.", zap)
print("ok")

# ---------- AKTUALNOŚCI ----------
KINDS = [("aktualnosc", "Aktualności"), ("zapowiedz", "Zapowiedzi"), ("relacja", "Relacje"), ("nabor", "Zapisy"), ("zbiorka", "Zbiórki")]
# Filtry w Aktualnościach: 7 obszarów z PROJ (pole "area" wpisu) i „Inne”. W filtrze i panelu „Seniorzy” zamiast pełnej nazwy projektu.
AREA_LABEL = {"seniorzy": "Seniorzy"}
AREA_OPTS = [(p[0], AREA_LABEL.get(p[0], p[1])) for p in PROJ] + [("inne", "Inne")]
filt = '<button type="button" class="filter" data-news-filter="all" aria-pressed="true">Wszystkie</button>' + "".join(f'<button type="button" class="filter" data-news-filter="{k}" aria-pressed="false">{l}</button>' for k, l in AREA_OPTS)
def _static_news():
    try: data = _json.load(open("posts.json", encoding="utf-8"))
    except Exception: return ""
    posts = [x for x in data.get("posts", []) if x.get("published") and x.get("title")]
    posts.sort(key=lambda x: x.get("date", ""), reverse=True)
    out = []
    for x in posts:
        e = html.escape
        body = "".join(f"<p>{e(par.strip())}</p>" for par in str(x.get("body", "")).split("\n\n") if par.strip())
        out.append(f'<article id="w-{e(x["id"])}"><h2>{e(x["title"])}</h2><p><time datetime="{e(x.get("date",""))}">{e(x.get("dateLabel") or x.get("date",""))}</time></p><p>{e(x.get("lead",""))}</p>{body}</article>')
    return '<div class="news-static">' + "".join(out) + '</div>'
STATIC_NEWS = _static_news()
akt = head("Aktualności", "Aktualności", f'Ogłoszenia, zapowiedzi i relacje. Szybkie informacje publikujemy też na <a href="{FB}" rel="noopener">Facebooku</a>.') + f'''
  <section class="section" aria-label="Wpisy">
    <div class="container">
      <div class="filters" role="group" aria-label="Pokaż wpisy z obszaru">{filt}</div>
      <p class="news-status" data-news-status role="status" hidden></p>
      <div id="news-all" class="news-list">{STATIC_NEWS}</div>
    </div>
  </section>
{CTA}'''
page("aktualnosci.html", "Aktualności: Aktywni Siechnice", "Ogłoszenia, zapowiedzi i relacje z turniejów siatkówki, zajęć i zbiórek Stowarzyszenia Aktywni Siechnice z gminy Siechnice.", akt, extra_js='<script src="posts.js"></script>')

# ---------- PANEL REDAKCJI ----------
kopt = "".join(f'<option value="{k}">{l}</option>' for k, l in [("aktualnosc", "Aktualność"), ("zapowiedz", "Zapowiedź wydarzenia"), ("relacja", "Relacja"), ("nabor", "Zapisy i nabór"), ("zbiorka", "Zbiórka")])
panel = head("Panel redakcji", "Panel redakcji", "Dodawaj i poprawiaj wpisy w Aktualnościach. Panel działa dla właściciela strony i osób z rolą Edytora.") + f'''
  <section class="section" aria-label="Edycja wpisów">
    <div class="container">
      <p id="gate" class="note" role="status">Wczytuję panel…</p>
      <div id="editor" class="panel" hidden>
        <form id="post-form" class="panel__form" novalidate>
          <h2 id="form-title">Nowy wpis</h2>
          <div class="fld"><label for="f-title">Tytuł</label><input id="f-title" maxlength="200" required autocomplete="off"></div>
          <div class="fld"><label for="f-lead">Zajawka</label><textarea id="f-lead" rows="2" maxlength="300" aria-describedby="f-lead-h"></textarea><small id="f-lead-h">Jedno lub dwa zdania. Widać je na karcie wpisu, pod zdjęciem, i na początku relacji.</small></div>
          <div class="fld-row">
            <div class="fld"><label for="f-kind">Rodzaj</label><select id="f-kind">{kopt}</select></div>
            <div class="fld"><label for="f-area">Obszar</label><select id="f-area">{"".join(f'<option value="{k}">{l}</option>' for k, l in AREA_OPTS)}</select></div>
            <div class="fld"><label for="f-date">Data wpisu</label><input id="f-date" type="date" required></div>
          </div>
          <fieldset class="fld fld-tags"><legend>Dodatkowe obszary</legend><small>Wpis pokaże się też w tych filtrach. Kolor karty zależy od obszaru głównego.</small><div class="tags-pick">{"".join(f'<label><input type="checkbox" name="f-tag" value="{k}"> {l}</label>' for k, l in AREA_OPTS)}</div></fieldset>
          <fieldset id="event-fields" class="fld-row" hidden>
            <legend>Wydarzenie</legend>
            <div class="fld"><label for="f-event">Termin</label><input id="f-event" type="date"></div>
            <div class="fld"><label for="f-time">Godzina</label><input id="f-time" maxlength="20" placeholder="np. 10:00–14:00"></div>
            <div class="fld fld--wide"><label for="f-place">Miejsce</label><input id="f-place" maxlength="200" placeholder="np. hala SP Siechnice"></div>
          </fieldset>
          <div class="fld"><label for="f-body">Treść</label><textarea id="f-body" rows="10" maxlength="20000" aria-describedby="f-body-h"></textarea><small id="f-body-h">Akapity oddziel pustą linią. Linki zaczynające się od https:// będą klikalne.</small></div>
          <div class="fld">
            <span class="fld__label">Zdjęcia <small id="f-photocount"></small></span>
            <ul id="f-photos" class="ph-list"></ul>
            <label class="btn btn--quiet btn--small ph-add"><input id="f-file" type="file" accept="image/*" multiple>Dodaj zdjęcia</label>
            <small id="f-upmsg" role="status"></small>
            <small>Pierwsze zdjęcie jest okładką. Zdjęcia zmniejszamy do 1600 px i usuwamy z nich dane o miejscu wykonania.</small>
          </div>
          <div class="fld-row">
            <div class="fld fld--wide"><label for="f-link">Link (opcjonalnie)</label><input id="f-link" type="url" maxlength="500" placeholder="https://"></div>
            <div class="fld"><label for="f-linklabel">Napis na przycisku</label><input id="f-linklabel" maxlength="60" placeholder="np. Zapisz się"></div>
          </div>
          <label class="chk"><input id="f-pub" type="checkbox" checked> Opublikuj od razu (odznacz, żeby zapisać szkic)</label>
          <div class="panel__acts"><button id="f-save" class="btn" type="submit">Zapisz wpis</button><button id="f-cancel" class="btn btn--quiet" type="button" hidden>Anuluj edycję</button></div>
          <p id="f-msg" class="panel__msg" role="status" aria-live="polite"></p>
        </form>
        <div class="panel__list">
          <h2>Wpisy</h2>
          <p id="entries-msg" role="status"></p>
          <ul id="entries" class="entries"></ul>
          <p><a href="aktualnosci.html">Zobacz Aktualności na stronie</a></p>
        </div>
      </div>
    </div>
  </section>'''
page("panel.html", "Panel redakcji: Aktywni Siechnice", "Dodawanie i edycja wpisów w Aktualnościach.", panel, extra_js='<script src="panel.js"></script>', robots=True)

if SITE:
    open("sitemap.xml", "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in SITEMAP) + "</urlset>\n")
open("robots.txt", "w", encoding="utf-8").write("User-agent: *\nDisallow: /panel.html\n" + (f"Sitemap: {SITE}/sitemap.xml\n" if SITE else ""))
