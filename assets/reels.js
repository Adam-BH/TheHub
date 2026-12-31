/* Lecteur de reels. <body data-reels=""> = toutes les matières, <body data-reels="conception"> = une matière.
   Les listes viennent de assets/reels-data.js, écrit par tools/reels/feed.py. */
(function () {
  "use strict";
  const root = new URL("../", document.currentScript.src).href, ALL = window.HUB_REELS;
  document.querySelectorAll("link[rel=icon]").forEach((l) => { l.href = l.href; }); // reste valable quand l'adresse change
  document.body.insertAdjacentHTML("beforeend", `
<header id="top"><a href="${root}index.html"><svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><path d="M14 4l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg><span>The Hub</span></a><nav id="tabs" aria-label="Matières"></nav></header>
<div id="wrap"><main id="feed" tabindex="0" aria-label="Reels"></main>
<div id="pause"><svg width="40" height="40" viewBox="0 0 40 40"><path d="M10 5l25 15-25 15z" fill="#fff"/></svg></div>
<div id="ui"><input id="seek" type="range" min="0" max="1000" value="0" aria-label="Position dans la vidéo"><div id="row">
<button id="menu">Chapitres</button><button id="speed" aria-label="Vitesse">1×</button><button id="snd">Son activé</button><button id="ok" aria-pressed="false">Compris</button></div></div>
<button id="start"><span><svg width="18" height="20" viewBox="0 0 18 20" aria-hidden="true"><path d="M1 1l16 9-16 9z" fill="#fff"/></svg>Commencer</span></button></div>
<dialog id="dlg" aria-label="Liste des reels"><div id="head"><span id="count"></span><button id="close" aria-label="Fermer">✕</button></div>
<div id="opts"><label id="mixl"><input type="checkbox" id="mix">Mélanger les matières</label><label><input type="checkbox" id="hide">Cacher les reels compris</label></div><div id="list"></div><div id="note"></div></dialog>`);
  const $ = (i) => document.getElementById(i);
  const get = (k, d) => { try { return JSON.parse(localStorage.getItem("reels-" + k)) ?? d; } catch { return d; } };
  const set = (k, v) => { try { localStorage.setItem("reels-" + k, JSON.stringify(v)); } catch { /* stockage indisponible */ } };
  const esc = (t) => t.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const meta = document.head.appendChild(document.createElement("meta")); meta.name = "theme-color";
  const done = {}; ALL.forEach((m) => { done[m.id] = get(m.id + "-done", []); });
  const R = ALL.flatMap((m) => m.reels.map((r, i) => ({ key: m.id + "/" + r[0], m, id: r[0], ch: r[1], titre: r[2], bg: r[3], url: root + m.page.replace(/\.html$/, "/") + r[0], rang: (i + 0.5) / m.reels.length })));
  const isDone = (r) => done[r.m.id].includes(r.id);
  let tab = document.body.dataset.reels, L = [], slides = [], cur = -1, on = false, drag = false, rate = get("rate", 1), blob = {};

  // Une seule balise <video>, déplacée d'un reel à l'autre : l'iPhone garde ainsi le son autorisé après le premier appui.
  const V = document.createElement("video"); V.playsInline = true; V.loop = true; V.preload = "auto";
  async function pre(r) {
    if (!r || blob[r.key]) return; blob[r.key] = "wait";
    try { const x = await fetch(r.url + ".mp4"); if (!x.ok) throw 0; blob[r.key] = URL.createObjectURL(await x.blob()); } catch { delete blob[r.key]; }
  }
  function play() {
    V.playbackRate = rate; const p = V.play();
    if (p) p.then(() => { $("pause").style.display = "none"; }).catch(() => { if (V.paused && on) $("pause").style.display = "grid"; });
  }
  const paint = (c) => { document.body.style.setProperty("--bg", c); meta.content = c; };
  function show(i) {
    if (i === cur || !L[i]) return;
    cur = i; const r = L[i], b = blob[r.key];
    set((tab || "tous") + "-pos", r.key); paint(r.bg);
    V.style.opacity = 0; V.src = b && b !== "wait" ? b : r.url + ".mp4"; slides[i].querySelector(".v").append(V);
    V.defaultPlaybackRate = rate; $("seek").value = 0; mark(); if (on) play();
    const near = new Set(L.slice(Math.max(0, i - 2), i + 3).map((x) => x.key));
    for (const k in blob) if (!near.has(k) && blob[k] !== "wait") { URL.revokeObjectURL(blob[k]); delete blob[k]; }
  }
  V.addEventListener("playing", () => { V.style.opacity = 1; pre(L[cur + 1]); });
  V.addEventListener("timeupdate", () => { if (!drag && V.duration) $("seek").value = 1000 * V.currentTime / V.duration; });
  V.addEventListener("error", () => { const r = L[cur]; if (r && blob[r.key]) { delete blob[r.key]; const c = cur; cur = -1; show(c); } });

  function mark() {
    const all = R.filter((r) => !tab || r.m.id === tab), d = L[cur] && isDone(L[cur]);
    $("ok").setAttribute("aria-pressed", !!d); $("ok").textContent = d ? "Compris ✓" : "Compris";
    $("count").textContent = all.filter(isDone).length + " sur " + all.length + " compris";
    $("list").innerHTML = L.map((r, i) => `<button data-go="${i}" aria-current="${i === cur}"><small>${tab ? "" : esc(r.m.nom) + "<br>"}${esc(r.ch.split(" · ")[0])}</small><span>${esc(r.titre)}</span><i>${isDone(r) ? "✓" : ""}</i></button>`).join("");
  }
  const go = (i, smooth = true) => { if (slides[i]) slides[i].scrollIntoView({ behavior: smooth ? "smooth" : "instant" }); };
  const seen = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) show(slides.indexOf(e.target)); }), { root: $("feed"), threshold: 0.6 });

  function load(keep) {
    const was = keep || get((tab || "tous") + "-pos", null), m = ALL.find((x) => x.id === tab);
    seen.disconnect(); V.pause(); $("pause").style.display = "none";
    let all = R.filter((r) => !tab || r.m.id === tab);
    // Mélange : les matières alternent, mais chacune reste dans l'ordre du cours.
    if (!tab && get("mix", true)) all = all.slice().sort((a, b) => a.rang - b.rang);
    L = get("hide", false) ? all.filter((r) => !isDone(r) || r.key === keep) : all;
    $("feed").innerHTML = L.length ? L.map((r, i) => `<section class="s" style="background:${r.bg}" aria-label="${esc(r.titre)}"><div class="v"><img src="${r.url}.jpg" alt="${esc(r.m.nom + ", " + r.ch + " : " + r.titre)}" ${i > 1 ? 'loading="lazy"' : ""}></div></section>`).join("")
      : '<section class="s"><div class="vide">Tout est compris ici.<br><button id="again">Revoir tous les reels</button></div></section>';
    slides = [...document.querySelectorAll(".s")]; cur = -1;
    $("ui").style.display = L.length ? "" : "none"; if ($("start")) $("start").style.display = L.length ? "" : "none";
    [...$("tabs").children].forEach((b) => { const x = b.dataset.tab === tab; b.setAttribute("aria-pressed", x); if (x) $("tabs").scrollLeft = b.offsetLeft - $("tabs").offsetLeft - 60; });
    $("mixl").hidden = !!tab; $("mix").checked = get("mix", true); $("hide").checked = get("hide", false);
    $("note").innerHTML = (m ? [m] : ALL).map((x) => `<p><b>${esc(x.nom)}.</b> ${esc(x.note)} <a href="${root}index.html#${x.id}">Documents de la matière</a></p>`).join("");
    document.title = (m ? m.nom + " · " + m.titre : "Tous les reels") + " · The Hub";
    try { history.replaceState(null, "", root + (m ? m.page : "reels.html")); } catch { /* ouvert en local */ }
    mark(); if (!L.length) return;
    let at = L.findIndex((r) => r.key === was);
    if (at < 0 && tab && !keep) at = L.indexOf(all[get(tab + "-at", 0)]); // ancienne position enregistrée
    at = Math.max(0, at); show(at); go(at, false); slides.forEach((s) => seen.observe(s));
  }

  $("tabs").innerHTML = [{ id: "", nom: "Tous" }, ...ALL].map((m) => `<button data-tab="${m.id}">${esc(m.nom)}</button>`).join("");
  $("tabs").onclick = (e) => { const b = e.target.closest("button"); if (b && b.dataset.tab !== tab) { tab = b.dataset.tab; load(); } };
  $("start").onclick = () => { on = true; $("start").remove(); play(); $("feed").focus({ preventScroll: true }); };
  const toggle = () => { if (V.paused) play(); else { V.pause(); $("pause").style.display = "grid"; } };
  $("feed").addEventListener("click", (e) => { if (e.target.id === "again") { set("hide", false); load(); } else if (on && L.length) toggle(); });
  $("seek").oninput = (e) => { drag = true; if (V.duration) V.currentTime = e.target.value / 1000 * V.duration; }; $("seek").onchange = () => { drag = false; };
  const RT = [1, 1.25, 1.5, 0.75]; $("speed").textContent = rate + "×";
  $("speed").onclick = () => { rate = RT[(RT.indexOf(rate) + 1) % RT.length]; set("rate", rate); V.playbackRate = V.defaultPlaybackRate = rate; $("speed").textContent = rate + "×"; };
  $("snd").onclick = () => { V.muted = !V.muted; $("snd").textContent = V.muted ? "Son coupé" : "Son activé"; };
  $("ok").onclick = () => { const r = L[cur], d = done[r.m.id]; done[r.m.id] = d.includes(r.id) ? d.filter((x) => x !== r.id) : [...d, r.id]; set(r.m.id + "-done", done[r.m.id]); mark(); };
  $("menu").onclick = () => { $("dlg").showModal(); const c = $("list").querySelector("[aria-current=true]"); if (c) c.scrollIntoView({ block: "center" }); };
  $("close").onclick = () => $("dlg").close();
  ["mix", "hide"].forEach((k) => { $(k).onchange = (e) => { set(k, e.target.checked); const playing = !V.paused; load(L[cur] && L[cur].key); if (on && !playing) { V.pause(); $("pause").style.display = "grid"; } if (!L.length) $("dlg").close(); }; });
  $("dlg").onclick = (e) => { const b = e.target.closest("[data-go]"); if (b) { $("dlg").close(); go(+b.dataset.go, false); } else if (e.target === $("dlg")) $("dlg").close(); };
  addEventListener("keydown", (e) => {
    if ($("dlg").open || e.target.id === "seek") return;
    if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); go(cur + (e.key === "ArrowDown" ? 1 : -1)); }
    else if (e.key === " " && on && L.length && e.target.tagName !== "BUTTON") { e.preventDefault(); toggle(); }
  });
  document.addEventListener("visibilitychange", () => { if (document.hidden && !V.paused) { V.pause(); $("pause").style.display = "grid"; } });
  if (tab && !ALL.some((m) => m.id === tab)) tab = "";
  load();
}());
