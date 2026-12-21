# Aktywni Siechnice: strona stowarzyszenia

Statyczna strona (HTML + CSS + JS), bez zależności i bez kroku budowania.

- `*.html`: podstrony, wygenerowane skryptem `_build.py` (`python3 _build.py`).
  Wspólne menu, stopka i treść są w `_build.py`; po zmianie uruchom go ponownie.
- `tokens.css`, `base.css`, `styles.css`, `site.css`: wygląd.
- `posts.js`: wyświetla wpisy (Aktualności) z `posts.json` oraz, na claude.ai, z bazy artefaktu.
- `panel.html` + `panel.js`: panel redakcji. Działa tylko w artefakcie na claude.ai (baza i zdjęcia są tam).
- `posts.json`: wpisy zapisane na stałe, widoczne dla każdego.
- `images/`: zdjęcia (zmniejszone, bez danych EXIF) i logo.

Poza claude.ai (np. GitHub Pages) strona działa w całości, a Aktualności pokazują wpisy z `posts.json`.
