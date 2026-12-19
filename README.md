# chiarea.com — sito statico

Sito statico (HTML/CSS/JS, nessun build step a runtime).

- `index.html` — italiano · `en/index.html` — inglese (generati da `build.py`)
- `css/site.css`, `js/site.js`, `assets/` (loghi, favicon, icone, font Lufga woff2)
- Per modificare i testi: edita `build.py` (dizionario `T`) e lancia `python3 build.py`.
- Il form contatti apre WhatsApp con il messaggio precompilato (nessun backend).

Deploy: Render static site (root `/`, publish `.`), poi dominio `chiarea.com` + `www` in CNAME.
