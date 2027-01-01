(function () {
  "use strict";
  const TYPES = window.HUB_TYPES, POUR = window.HUB_POUR;
  const subjects = window.HUB_CATALOG.map((s) => Object.assign({}, s, { docs: s.docs.slice() }));
  const state = { q: "", pour: "all", type: "all", niveau: "all" };
  const opened = new Set();
  // « 1 DS · 3 examens · 2 extras » : ce qui se cache derrière la ligne à déplier.
  const count = (l) => {
    const n = (t) => l.filter((d) => t === "doc" ? d.doc : d.type === t && !d.doc).length, many = (x, w) => x && x + " " + w + (x > 1 ? "s" : "");
    return [n("doc") && n("doc") + " doc à imprimer", n("ds") && n("ds") + " DS", many(n("examen"), "examen"), many(n("extra"), "extra")].filter(Boolean).join(" · ");
  };
  const $ = (id) => document.getElementById(id);
  const plain = (v) => String(v || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  const semLabel = (s) => s.niveau.toUpperCase() + " · " + s.sem.replace(/^sem/, "Semestre ");

  function el(tag, cls, text) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  function matches(s, d) {
    if (state.pour !== "all" && d.pour !== state.pour) return false;
    if (state.type !== "all" && (state.type === "corrige" ? d.type !== "ds" && d.type !== "examen" : d.type !== state.type)) return false;
    if (state.niveau !== "all" && s.niveau !== state.niveau) return false;
    const hay = plain([s.nom, TYPES[d.type], POUR[d.pour], d.avenir ? "à venir" : "", d.doc ? "doc document imprimer" : "", d.titre, d.desc, d.mots, s.niveau, s.sem].join(" "));
    return plain(state.q).split(/\s+/).every((w) => hay.includes(w));
  }

  function docLink(d) {
    const a = el(d.avenir ? "div" : "a", d.avenir ? "doc doc-avenir" : "doc");
    if (!d.avenir) a.href = d.path;
    const t = el("span", "doc-title", d.titre + (d.pour || d.doc ? " " : ""));
    if (d.doc) t.append(el("span", "badge badge-doc", "DOC"), " ");
    if (d.pour) t.appendChild(el("span", "badge badge-" + d.pour, POUR[d.pour]));
    if (d.avenir) t.appendChild(el("span", "badge badge-avenir", "À venir"));
    a.appendChild(t);
    if (d.desc) a.appendChild(el("span", "doc-desc", d.desc));
    if (!d.doc) return a;
    // Document à apporter à l'examen : un bouton qui l'ouvre et lance l'impression.
    const box = el("div", "doc-wrap"), print = el("a", "doc-print", "Imprimer");
    print.href = d.path + "#imprimer";
    print.setAttribute("aria-label", "Imprimer : " + d.titre);
    box.append(a, print);
    return box;
  }

  function render() {
    const groups = $("groups"), rail = $("rail");
    groups.textContent = "";
    rail.textContent = "";
    let total = 0, soon = 0;
    const sems = new Map();
    subjects.forEach((s) => {
      const docs = s.docs.filter((d) => matches(s, d));
      if (!docs.length) return;
      const ready = docs.filter((d) => !d.avenir).length;
      total += ready;
      soon += docs.length - ready;
      const k = s.niveau + "/" + s.sem;
      if (!sems.has(k)) sems.set(k, []);
      sems.get(k).push({ s, docs, ready });
    });
    Array.from(sems.keys()).sort().reverse().forEach((k) => {
      const list = sems.get(k), label = semLabel(list[0].s);
      const sec = el("section", "semester-section");
      sec.appendChild(el("h2", "section-title", label));
      const grid = el("div", "matiere-grid");
      rail.appendChild(el("span", "rail-sem", label));
      list.forEach(({ s, docs, ready }) => {
        const card = el("article", "matiere");
        card.id = s.id;
        card.appendChild(el("h3", "matiere-name", s.nom));
        const rows = (groups, into) => groups.forEach((group) => {
          const type = group[0], items = docs.filter((d) => type === "doc" ? d.doc : !d.doc && group.includes(d.type));
          if (!items.length) return;
          const row = el("div", "doc-row type-" + type), box = el("div", "doc-list");
          row.appendChild(el("span", "doc-type", type === "doc" ? "À imprimer" : TYPES[type]));
          items.forEach((d) => box.appendChild(docLink(d)));
          row.appendChild(box);
          into.appendChild(row);
        });
        rows([["resume"]], card);
        // Même règle pour toutes les matières : les résumés restent visibles, le reste s'ouvre au clic.
        // Une recherche ou un filtre ouvre tout.
        const rest = docs.filter((d) => d.type !== "resume");
        if (rest.length) {
          const fold = el("details", "doc-fold"), sum = el("summary", "", "Corrigés et extras ");
          sum.appendChild(el("span", "fold-count", count(rest)));
          fold.open = opened.has(s.id) || Boolean(state.q) || state.pour !== "all" || state.type !== "all";
          sum.addEventListener("click", () => { opened[fold.open ? "delete" : "add"](s.id); });
          fold.appendChild(sum);
          rows([["doc"], ["ds", "examen"], ["extra"]], fold);
          card.appendChild(fold);
        }
        grid.appendChild(card);
        const link = el("a", "rail-link", s.nom);
        link.href = "#" + s.id;
        link.appendChild(el("span", "", String(ready)));
        rail.appendChild(link);
      });
      sec.appendChild(grid);
      groups.appendChild(sec);
    });
    $("empty").hidden = total + soon > 0;
    $("status").textContent = total + " document" + (total > 1 ? "s" : "") + (soon ? " · " + soon + " à venir" : "") + " · " + rail.querySelectorAll("a").length + " matière" + (rail.querySelectorAll("a").length > 1 ? "s" : "");
  }

  function chips(box, items, key) {
    items.forEach(([value, label]) => {
      const b = el("button", "chip", label);
      b.type = "button";
      b.setAttribute("aria-pressed", String(state[key] === value));
      b.addEventListener("click", () => {
        state[key] = value;
        Array.from(box.children).forEach((c) => c.setAttribute("aria-pressed", String(c === b)));
        render();
      });
      box.appendChild(b);
    });
  }

  function resume() {
    try {
      const last = JSON.parse(localStorage.getItem("hub-last"));
      if (!last || !subjects.some((s) => s.docs.some((d) => d.path && d.path.split("#")[0] === last.path))) return;
      const a = $("resume");
      a.href = last.path + (last.hash || "");
      a.textContent = "Reprendre : " + last.titre + " →";
      a.hidden = false;
    } catch (e) { /* stockage indisponible */ }
  }

  // Rangée de reels : tous ensemble, puis une vignette par matière.
  function reels() {
    const list = window.HUB_REELS || [], box = $("reels");
    if (!list.length || !box) return;
    const read = (k) => { try { return JSON.parse(localStorage.getItem("reels-" + k)); } catch (e) { return null; } };
    const seen = (m) => (read(m.id + "-done") || []).length;
    const count = (n, done) => n + " vidéos" + (done ? ", " + done + " comprise" + (done > 1 ? "s" : "") : "");
    const n = list.reduce((t, m) => t + m.reels.length, 0), min = list.reduce((t, m) => t + m.min, 0);
    const head = el("div", "reels-head"), h = el("h2", "section-title", "Reels"), row = el("div", "reels-row");
    h.id = "reelsTitle";
    head.append(h, el("p", "", "Le cours en vidéos d'une minute, en anglais avec les termes en français."));
    const tile = (cls, href, nom, info) => {
      const a = el("a", "reel-tile" + cls), s = el("span");
      a.href = href;
      s.append(el("strong", "", nom), info);
      a.appendChild(s);
      row.appendChild(a);
      return a;
    };
    tile(" reel-all", "reels.html", "Tous les reels", count(n, list.reduce((t, m) => t + seen(m), 0)) + ", " + Math.floor(min / 60) + "\u00a0h\u00a0" + String(min % 60).padStart(2, "0"))
      .insertAdjacentHTML("afterbegin", '<svg viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="20.5" fill="none" stroke="#fff" stroke-width="3"/><path d="M17 13l15 9-15 9z" fill="#fff"/></svg>');
    list.forEach((m) => {
      const id = String(read(m.id + "-pos") || "").split("/")[1], r = m.reels.find((x) => x[0] === id) || m.reels[0];
      const img = el("img");
      img.src = m.page.replace(/\.html$/, "/") + r[0] + ".jpg";
      img.alt = "";
      tile("", m.page, m.nom, count(m.reels.length, seen(m)) + ", " + m.min + " min").prepend(img);
    });
    box.append(head, row);
    box.hidden = false;
  }

  // Une page poussée sur GitHub mais absente du catalogue apparaît quand même, rangée selon son dossier.
  async function discover() {
    const r = window.HUB_REPO;
    if (!r) return;
    try {
      const res = await fetch("https://api.github.com/repos/" + r.owner + "/" + r.repo + "/git/trees/main?recursive=1");
      if (!res.ok) return;
      const known = new Set(subjects.flatMap((s) => s.docs.filter((d) => d.path).map((d) => d.path.split("#")[0])));
      const folders = { cours: "resume", ds: "ds", examen: "examen", extra: "extra" };
      const name = (slug) => slug.replace(/[-_]+/g, " ").replace(/^./, (c) => c.toUpperCase());
      let added = 0;
      (await res.json()).tree.forEach((f) => {
        const m = f.path.match(/^pages\/([^/]+)\/([^/]+)\/([^/]+?)(?:\.html|\/(?:([^/]+)\/)?([^/]+)\.html)$/);
        if (!m || known.has(f.path)) return;
        let s = subjects.find((x) => x.id === m[3] && x.niveau === m[1] && x.sem === m[2]);
        if (!s) { s = { id: m[3], niveau: m[1], sem: m[2], nom: name(m[3]), docs: [] }; subjects.push(s); }
        s.docs.push({ type: m[5] ? folders[m[4]] || "extra" : "resume", pour: POUR[m[4]] ? m[4] : undefined, path: f.path, titre: name(m[5] || m[3]) });
        added++;
      });
      if (added) render();
    } catch (e) { /* hors ligne : le catalogue suffit */ }
  }

  $("search").addEventListener("input", (e) => { state.q = e.target.value.trim(); render(); });
  document.addEventListener("keydown", (e) => {
    if (e.key === "/" && !/input|select|textarea/i.test(e.target.tagName)) { e.preventDefault(); $("search").focus(); }
  });
  chips($("pour"), [["all", "Tout"], ["ds", "Pour le DS"], ["examen", "Pour l'examen"]], "pour");
  chips($("types"), [["all", "Tous types"], ["resume", "Résumés"], ["corrige", "Corrigés"], ["extra", "Extras"]], "type");
  chips($("niveaux"), [["all", "GL2 + GL3"], ["gl3", "GL3"], ["gl2", "GL2"]], "niveau");
  render();
  resume();
  reels();
  if (location.hash.length > 1) { const t = $(location.hash.slice(1)); if (t) t.scrollIntoView(); }
  discover();
}());
