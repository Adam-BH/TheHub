# Rules for AI agents

Read this before you touch the repo. These rules apply to every agent and every session.
The Hub is Adam's public revision site: https://adam-bh.github.io/TheHub/ (GitHub Pages, `main` branch, no build step).

## 1. Where a file goes

```text
pages/<niveau>/<semestre>/          gl2, gl3 … / sem1, sem2
├── <matiere>.html                  the main résumé, one per matière
└── <matiere>/
    ├── cours/                      other résumés (e.g. the chapters after the DS)
    ├── ds/                         corrected DS, and simulators of one DS exercise
    ├── examen/                     corrected exams, mock exams, exam-style QCM
    └── extra/                      mind maps, general simulators, anything else
```

Ask in this order, and stop at the first yes:

1. Is it about a **DS**? → `ds/`
2. Is it about an **exam**, or practice for one? → `examen/`
3. Does it **teach chapters**? → first résumé of the matière: `<matiere>.html`. Next ones: `cours/`
4. Anything else → `extra/`

- **One page, one use.** Do not mix DS material, exam material, and corrected papers in one file. Chapters of the DS, chapters of the exam, and each corrected DS or exam get their own page, linked to each other. Corrected TDs stay with their chapters.
- **Exception, secondary subjects** (Sociologie, Commerce, Arabe): one file per matière holds everything, in three tabs: `#cours` (DS material), `#corriges` (corrected DS), `#examen` (after the DS). Their exam content changes every year, so the exam tab stays "à venir" until this year's course is available. Add it in that tab, not in a new file, then remove the placeholder.
- **Never** put a page directly in `<matiere>/` or in `pages/`.
- Images, videos and other files used by one page sit next to that page. Keep each under 25 MB.
- Reuse an existing matière id from `assets/catalog.js`. Do not create a near-duplicate (`reseaux` next to `reseau`).
- One page covers one matière. Never group several matières in one file.

## 2. Names

- Lowercase, hyphens, no accents, no spaces: `plne-graphes.html`.
- DS and exams start with type and year: `ds-2025-corrige.html`, `examen-2024-corrige.html`.
- No `v2`, `final` or `new` in names. Update the existing page; git keeps the history.

## 3. Adding a page: checklist

1. Put the file in the right folder (section 1).
2. Add one entry to **`assets/catalog.js`**. It drives the home page, the search and the "Documents" menu:
   `{ type, pour, path, titre, desc, mots }`
   - `type`: `resume` | `ds` | `examen` | `extra`, and it must match the folder (`cours/` → `resume`)
   - `pour`: `ds` | `examen`, the test this page prepares for. It is shown as a badge. Chapters taught before the DS are `ds`, later ones are `examen`
   - `titre`: starts with the chapters, `Ch. 1–3 · Propositions et prédicats`, without the matière name. If the chapter numbers are unknown, name the theme; never invent a number
   - `desc`: one sentence. `mots`: extra search words
   - `doc: true`: a printable document to bring to an exam where documents are allowed (type `examen`). It gets a DOC badge and an « Imprimer » button, which opens the page with `#imprimer`; the page must then call `window.print()`. A4 pages, and a PDF of the same name next to it, made from the page with Chrome: rebuild it after every change. Model and generator: `tools/doc-examen/` (`make.py` builds the page and the PDF)
   - No "Nouveau" mark on anything
   - The page's `<title>` and header line carry the same chapters and DS or Examen
   - **Placeholder:** material that exists in the course but is not published yet gets `avenir: true` and **no `path`**. It shows greyed out as "À venir". When you publish it, replace the placeholder with the real entry. If the scope is not certain, say "à confirmer" in `desc`
3. Load the shared header (breadcrumb and "Documents" menu) just before `</head>`, with the right number of `../`:
   ```html
   <script src="../../../../../assets/catalog.js"></script>
   <script src="../../../../../assets/page-nav.js"></script>
   ```
4. If the matière's main résumé has a "Docs additionnelles" section, add a card there.
5. Run `node tools/check.js --write`. It rebuilds `INDEX.md` (never edit that file by hand) and checks everything.

## 4. Moving, renaming, deleting

- **Moving or renaming:** use `git mv`, fix the links in both directions, update the catalogue, and add the old address to the map in `404.html`. People have bookmarks.
- **Deleting:** only when Adam asks for that exact file.
- Do not reorganise the repo or restyle existing pages unless Adam asks.

## 5. Content

- Self-contained HTML: CSS and JS inside the page. External: Google Fonts and KaTeX only.
- Follow the look described in `assets/prompt.md` (parchment, burgundy, teal, gold). When you split or add a page, start from a sibling page of the same kind so headers, boxes, tables and buttons match. For file location and delivery, this file wins over `prompt.md`.
- Write in the language of the course, usually French. Keep the prof's terms and notation.
- Explain from zero: say where each term comes from, give an example that works and one that fails, then an exam recipe.
- **Sources: this year's Google Classroom first.** The Drive holds older years. When both exist, follow Classroom for the chapter list, notation and exercises. Use Drive only for what Classroom does not have, and say on the page that it comes from another year.
- Check every number by computing it. If the course or an official correction is wrong, say so and show why.
- Say what a correction is based on. Label it as unofficial when it is, and mark slides from another year.
- **The repo is public.** Never commit course PDFs, exam scans, other students' files, personal data, keys or tokens.
- Publish only what Adam asked to publish. His side projects and drafts stay offline.

### Long lists

On the home page every matière looks the same: only the résumés are visible, and the corrigés and extras sit behind one line, « Corrigés et extras », that opens on click (`assets/hub.js`). A search or a filter opens it. Inside a page, the « Docs additionnelles » section is folded the same way by `assets/page-nav.js`, whatever the number of cards. Do not add a second list by hand.

### Reels

When Adam asks for reels of a matière, read **`tools/reels/README.md`** first and follow it. It holds the method, the style, the voice and the tools, so every matière gets the same kind of reels. Result: one page `pages/<niveau>/<semestre>/<matiere>/extra/reels.html`, type `extra`, with its videos in `extra/reels/`. The page `reels.html` at the root plays the reels of every matière together. It and the reels row on the home page are fed by `assets/reels-data.js`, which `tools/reels/feed.py` writes: never edit it by hand.

## 6. Before pushing

1. `node tools/check.js` prints `OK`.
2. Open the page at desktop width and at 390 px: no console error, no sideways scroll of the page, every button works.
3. Open `index.html`: the new document shows up under the right matière and in the search.

## 7. Publishing

- Start from the latest `origin/main`. Never force-push and never rewrite published history.
- One topic per commit, message like `matiere: what changed` (e.g. `reseau: corrigé examen 2025`).
- Push to `main` over **SSH**. Agents without SSH access use the bridge on Adam's PC: drop a `git format-patch` file in `~/Documents/9rayaCTX/_hub-bridge/outbox/`, and it is applied and pushed within about 30 seconds. Never edit or run git inside `_hub-bridge/thehub/`.
- Say "published" only after `status.log` shows `pushed`, or the live page has the change. Pages can take a minute or two to update.
- Do not publish these pages anywhere else.
