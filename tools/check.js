#!/usr/bin/env node
/* Vérifie le rangement du Hub. Sans dépendance.
   node tools/check.js          → vérifie (code de sortie 1 si erreur)
   node tools/check.js --write  → régénère INDEX.md depuis assets/catalog.js, puis vérifie */
"use strict";
const fs = require("fs"), path = require("path");
const root = path.resolve(__dirname, "..");
process.chdir(root);
global.window = {};
const { catalog, types, pour } = require(path.join(root, "assets/catalog.js"));
const SITE = "https://adam-bh.github.io/TheHub/";
const FOLDERS = { cours: "resume", ds: "ds", examen: "examen", extra: "extra" };
const errors = [], err = (m) => errors.push(m);
const strip = (p) => p.split("#")[0];
const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => {
  const p = d + "/" + e.name;
  return e.isDirectory() ? walk(p) : [p];
});

// INDEX.md
let index = "# Index du Hub\n\nTous les documents, par matière. Site : " + SITE + "\n", group = "";
for (const s of catalog) {
  const k = s.niveau.toUpperCase() + " · " + s.sem.replace("sem", "Semestre ");
  if (k !== group) { index += "\n## " + k + "\n"; group = k; }
  index += "\n### " + s.nom + "\n\n| Type | Pour | Document | Fichier |\n|---|---|---|---|\n";
  for (const d of s.docs) index += d.avenir
    ? `| ${types[d.type]} | ${pour[d.pour] || ""} | *${d.titre}* | à venir |\n`
    : `| ${types[d.type]} | ${pour[d.pour] || ""} | [${d.titre}](${SITE}${d.path}) | \`${strip(d.path)}\` |\n`;
}
if (process.argv.includes("--write")) fs.writeFileSync("INDEX.md", index);
else if (!fs.existsSync("INDEX.md") || fs.readFileSync("INDEX.md", "utf8") !== index) err("INDEX.md n'est pas à jour : lance `node tools/check.js --write`");

// Catalogue
const listed = new Map(), ids = new Set();
for (const s of catalog) {
  if (ids.has(s.id)) err("id de matière en double : " + s.id);
  ids.add(s.id);
  for (const d of s.docs) {
    const nom = d.path || s.id + " / " + d.titre;
    if (d.nouveau) err(nom + " : « nouveau » n'est plus utilisé, retire-le");
    if (d.pour ? !pour[d.pour] : s.niveau === "gl3") err(nom + " : pour doit valoir ds ou examen");
    if (pour[d.type] && d.pour !== d.type) err(nom + " : un doc de type " + d.type + " doit avoir pour: \"" + d.type + "\"");
    if (d.avenir) {
      if (d.path) err(nom + " : un doc « avenir » n'a pas de path. Publié ? retire avenir");
      if (!types[d.type] || !d.titre || !d.desc) err(nom + " : type, titre ou desc manquant");
      continue;
    }
    if (!d.path) { err(nom + " : path manquant (ou avenir: true)"); continue; }
    if (listed.has(strip(d.path))) err(d.path + " : deux fois dans le catalogue");
    if (!types[d.type]) err(d.path + " : type inconnu « " + d.type + " »");
    if (!d.titre || !d.desc) err(d.path + " : titre ou desc manquant");
    if (!fs.existsSync(strip(d.path))) err("dans le catalogue mais absent du dépôt : " + d.path);
    listed.set(strip(d.path), d.type);
  }
}

// Pages
const RE = /^pages\/gl\d\/sem\d\/([a-z0-9-]+)(?:\.html|\/(cours|ds|examen|extra)\/[a-z0-9-]+\.html)$/;
for (const f of walk("pages").filter((p) => p.endsWith(".html"))) {
  const m = f.match(RE);
  if (!m) err("mal rangé ou mal nommé : " + f);
  if (!listed.has(f)) err("absent de assets/catalog.js : " + f);
  else if (m && listed.get(f) !== (m[2] ? FOLDERS[m[2]] : "resume")) err(f + " : le type du catalogue ne correspond pas au dossier");
  const html = fs.readFileSync(f, "utf8"), dir = path.posix.dirname(f);
  for (const js of ["catalog.js", "page-nav.js"]) if (!html.includes("assets/" + js + '"')) err(f + " : ne charge pas assets/" + js);
  if (!/<title>[^<]+<\/title>/.test(html)) err(f + " : <title> manquant");
  for (const [, u] of html.matchAll(/(?:href|src)="([^"]*)"/g)) {
    if (!u || /^(https?:|data:|mailto:|javascript:|#|\/\/)/.test(u) || u.includes("${")) continue;
    if (!fs.existsSync(path.posix.join(dir, decodeURIComponent(u.split(/[?#]/)[0])))) err(f + " : lien cassé → " + u);
  }
}
// Reels : la liste commune et les fichiers doivent correspondre
require(path.join(root, "assets/reels-data.js"));
for (const m of window.HUB_REELS) {
  if (!ids.has(m.id)) err("reels-data.js : matière inconnue « " + m.id + " »");
  if (!listed.has(m.page)) err("reels-data.js : page absente du catalogue : " + m.page);
  for (const r of m.reels) for (const x of [".mp4", ".jpg"]) if (!fs.existsSync(m.page.replace(/\.html$/, "/") + r[0] + x)) err("reel manquant : " + m.id + "/" + r[0] + x);
}
for (const f of listed.keys()) if (f.endsWith("/extra/reels.html")) {
  if (!window.HUB_REELS.some((m) => m.page === f)) err(f + " : absent de assets/reels-data.js, relance tools/reels/feed.py");
  if (!fs.readFileSync(f, "utf8").includes("assets/reels.js")) err(f + " : ancien lecteur, relance tools/reels/feed.py");
}
for (const f of walk("pages")) if (fs.statSync(f).size > 25e6) err(f + " : plus de 25 Mo");

if (errors.length) { console.error(errors.length + " problème(s) :\n- " + errors.join("\n- ")); process.exit(1); }
const soon = catalog.reduce((n, s) => n + s.docs.filter((d) => d.avenir).length, 0);
console.log("OK : " + listed.size + " pages, " + soon + " à venir, " + catalog.length + " matières, tout est rangé.");
