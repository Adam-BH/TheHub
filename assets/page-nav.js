/* En-tête commun à toutes les pages : fil d'Ariane à gauche, menu des autres documents de la matière à droite. */
(function () {
  "use strict";
  var me = document.currentScript, root = new URL("../", me.src);
  function build() {
    var path = decodeURIComponent(location.pathname), all = window.HUB_CATALOG || [], T = window.HUB_TYPES || {}, P = window.HUB_POUR || {};
    var isHere = function (d) { return !!d.path && path.endsWith("/" + d.path.split("#")[0]); };
    var s = all.filter(function (x) { return x.docs.some(isHere); })[0];
    if (!s) return;
    var cur = s.docs.filter(isHere)[0];
    var last = function () {
      try {
        localStorage.setItem("hub-last", JSON.stringify({ path: cur.path.split("#")[0], titre: s.nom + ", " + cur.titre }));
      } catch (e) { /* stockage indisponible */ }
    };
    if (document.body.hasAttribute("data-reels")) { last(); return; } // les reels ont leur propre en-tête
    var css = document.createElement("style");
    css.textContent = ".hub-back{display:none!important}" +
      ".hubnav{position:relative;z-index:60;box-sizing:border-box;display:flex;align-items:center;justify-content:space-between;gap:16px;width:100%;max-width:1180px;margin:0 auto;padding:12px 18px 0;font:400 15.5px/1.35 Newsreader,Georgia,serif;color:#756956;text-align:left}" +
      ".hubnav *{box-sizing:border-box}.hubnav p{margin:0;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:inherit;font:inherit}" +
      ".hubnav a{color:#4a3f32;text-decoration:none}.hubnav p a{display:inline-block;padding:9px 0}.hubnav p a:hover{color:#7b2d26;text-decoration:underline;text-underline-offset:3px}" +
      ".hubnav i{font-style:normal;margin:0 9px;color:#b9ad95}" +
      ".hubnav details{flex:none;position:relative;margin:0;padding:0;border:0;background:none}" +
      ".hubnav summary{list-style:none;cursor:pointer;margin:0;padding:9px 0;color:#7b2d26;font:inherit;white-space:nowrap}.hubnav summary::-webkit-details-marker{display:none}.hubnav summary::marker{content:''}" +
      ".hubnav summary::after{content:'';display:inline-block;width:6px;height:6px;margin:0 2px 3px 9px;border:solid currentColor;border-width:0 1.5px 1.5px 0;transform:rotate(45deg)}.hubnav details[open] summary::after{transform:rotate(-135deg);margin-bottom:-1px}" +
      ".hubnav summary:hover{text-decoration:underline;text-underline-offset:3px}.hubnav a:focus-visible,.hubnav summary:focus-visible{outline:2px solid #2c5664;outline-offset:2px;border-radius:3px}" +
      ".hubnav ul{position:absolute;right:0;top:100%;width:min(440px,calc(100vw - 36px));max-height:70vh;overflow-y:auto;margin:4px 0 0;padding:6px;list-style:none;background:#fbf8f0;border:1px solid #c8bfa8;border-radius:8px;box-shadow:0 18px 40px -22px rgba(31,26,20,.5)}" +
      ".hubnav li{margin:0;padding:0;color:inherit}.hubnav li>*{display:flex;align-items:baseline;justify-content:space-between;gap:14px;padding:9px 11px;border-radius:5px;color:#1f1a14}" +
      ".hubnav li a:hover{background:#efe7d5}.hubnav li a[aria-current]{background:#efe7d5;color:#7b2d26}" +
      ".hubnav li.grp{padding:10px 11px 3px;font:500 11px/1.5 'JetBrains Mono',ui-monospace,Menlo,monospace;color:#756956}" +
      ".hubnav li>span{color:#756956;font-style:italic}" +
      ".hubnav small{flex:none;font:500 11px/1.5 'JetBrains Mono',ui-monospace,Menlo,monospace;font-style:normal;color:#2c5664}.hubnav small.examen{color:#7b2d26}.hubnav small.avenir{color:#756956}" +
      ".hub-fold{margin:0;padding:0;border:1px solid #c9bfac;border-radius:8px;background:#fbf8f0}.hub-fold>summary{padding:12px 16px;cursor:pointer;color:#7b2d26;font:500 16px/1.4 Newsreader,Georgia,serif}.hub-fold[open]{padding:0 16px 16px}.hub-fold[open]>summary{margin:0 -16px}.hub-fold>summary:focus-visible{outline:2px solid #2c5664;outline-offset:2px}" +
      "@media(max-width:480px){.hubnav{padding:8px 16px 0;gap:12px}.hubnav i{margin:0 6px}}" +
      "@media print{.hubnav{display:none}}";
    document.head.appendChild(css);
    var el = function (tag, text) { var e = document.createElement(tag); if (text) e.textContent = text; return e; };
    var link = function (text, href) { var a = el("a", text); a.href = new URL(href, root).href; return a; };
    var nav = el("nav"), crumb = el("p");
    nav.className = "hubnav";
    nav.setAttribute("aria-label", "Navigation du Hub");
    crumb.append(link("The Hub", "index.html"), el("i", "/"), link(s.nom, "index.html#" + s.id));
    nav.appendChild(crumb);
    if (s.docs.filter(function (d) { return d.path; }).length > 1) {
      var menu = el("details"), list = el("ul");
      menu.appendChild(el("summary", "Documents"));
      var kind = { resume: "Résumés", ds: "Corrigés", examen: "Corrigés", extra: "Extras" }, vu = "", many = s.docs.length > 4;
      s.docs.slice().sort(function (a, b) { return (!!a.avenir - !!b.avenir) || (!!b.doc - !!a.doc); }).forEach(function (d) {
        var g = d.avenir ? "À venir" : d.doc ? "À imprimer" : kind[d.type];
        if (many && g !== vu) { var h = el("li", g); h.className = "grp"; list.appendChild(h); vu = g; }
        var li = el("li"), row = d.avenir ? el("span") : link("", d.path);
        row.appendChild(el("b", d.titre)).style.fontWeight = 400;
        var tag = el("small", d.avenir ? "à venir" : d.doc ? "DOC" : P[d.pour] || T[d.type]);
        tag.className = d.avenir ? "avenir" : d.pour || "";
        row.appendChild(tag);
        if (d === cur) row.setAttribute("aria-current", "page");
        li.appendChild(row);
        list.appendChild(li);
      });
      menu.appendChild(list);
      nav.appendChild(menu);
      document.addEventListener("click", function (e) { if (!menu.contains(e.target)) menu.open = false; });
      document.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.open) { menu.open = false; menu.firstChild.focus(); } });
    }
    document.body.insertBefore(nav, document.body.firstChild);
    // « Docs additionnelles » : une seule ligne à déplier sur toutes les pages, pour que le cours arrive tout de suite.
    var extra = document.querySelector("section.add-docs"), grid = extra && extra.querySelector(".grid");
    if (grid && grid.children.length) {
      var fold = el("details"), n = grid.children.length;
      fold.className = "hub-fold";
      fold.appendChild(el("summary", "Autres documents de la matière (" + n + ")"));
      while (extra.firstChild) fold.appendChild(extra.firstChild);
      extra.appendChild(fold);
      if (location.hash === "#additional-docs") fold.open = true;
    }
    last();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build); else build();
}());
