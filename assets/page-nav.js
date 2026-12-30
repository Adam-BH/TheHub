/* Barre commune à toutes les pages : Hub, matière, et les autres docs de la même matière. */
(function () {
  "use strict";
  var me = document.currentScript, root = new URL("../", me.src);
  function build() {
    var path = decodeURIComponent(location.pathname), all = window.HUB_CATALOG || [], T = window.HUB_TYPES || {}, P = window.HUB_POUR || {};
    var file = function (d) { return (d.path || "\n").split("#")[0]; };
    var here = all.filter(function (s) { return s.docs.some(function (d) { return path.endsWith("/" + file(d)); }); });
    if (!here.length) return;
    var css = document.createElement("style");
    css.textContent = ".hub-back{display:none!important}" +
      ".hubbar{position:relative;z-index:60;display:flex;align-items:center;gap:6px;padding:8px 14px;background:#fbf8f0;border-bottom:1px solid #c8bfa8;overflow-x:auto;scrollbar-width:thin;font:500 12px/1.3 'JetBrains Mono',ui-monospace,Menlo,Consolas,monospace;color:#4a3f32}" +
      ".hubbar a,.hubbar b{flex:none;white-space:nowrap;font-weight:500}" +
      ".hubbar a{display:inline-flex;align-items:center;min-height:32px;padding:4px 10px;border:1px solid transparent;border-radius:6px;color:#1f1a14;text-decoration:none}" +
      ".hubbar a:hover{border-color:#7b2d26}.hubbar a:focus-visible{outline:2px solid #2c5664;outline-offset:-2px}" +
      ".hubbar .home{position:sticky;left:0;z-index:1;border-color:#c8bfa8;background:#fbf8f0}.hubbar b{padding:0 6px;color:#7b2d26}" +
      ".hubbar a[aria-current]{background:#7b2d26;color:#fff}" +
      ".hubbar i{font-style:normal;color:#756956;margin-right:6px}.hubbar a[aria-current] i{color:#f7e8b8}" +
      ".hubbar u{flex:none;text-decoration:none;margin-left:8px;padding:1px 7px;border-radius:9px;border:1px solid currentColor;font-size:10.5px;color:#2c5664;background:#fbf8f0}.hubbar u.examen{color:#7b2d26}" +
      ".hubbar span{flex:none;white-space:nowrap;padding:4px 10px;border:1px dashed #c8bfa8;border-radius:6px;color:#756956}" +
      "@media print{.hubbar{display:none}}";
    document.head.appendChild(css);
    var bar = document.createElement("nav");
    bar.className = "hubbar";
    bar.setAttribute("aria-label", "Navigation du Hub");
    function add(text, href, cls, tag) {
      var a = document.createElement("a");
      a.href = new URL(href, root).href;
      if (cls) a.className = cls;
      if (tag) { var i = document.createElement("i"); i.textContent = tag; a.appendChild(i); }
      a.appendChild(document.createTextNode(text));
      bar.appendChild(a);
      return a;
    }
    var multi = here.length > 1;
    add("← Hub", multi ? "index.html" : "index.html#" + here[0].id, "home");
    var b = document.createElement("b");
    b.textContent = multi ? "Matières secondaires" : here[0].nom;
    bar.appendChild(b);
    var links = [];
    here.forEach(function (s) {
      s.docs.forEach(function (d) {
        var a = d.avenir ? document.createElement("span") : add(multi ? s.nom : d.titre, d.path, "", multi ? "" : T[d.type]);
        if (d.avenir) { a.textContent = "À venir : " + d.titre; bar.appendChild(a); }
        if (d.pour) { var u = document.createElement("u"); u.className = d.pour; u.textContent = P[d.pour]; a.appendChild(u); }
        if (d.avenir) return;
        links.push([a, d]);
      });
    });
    function mark() {
      links.forEach(function (l) {
        var h = l[1].path.split("#")[1], on = path.endsWith("/" + file(l[1])) && (!h || location.hash === "#" + h);
        if (on) l[0].setAttribute("aria-current", "page"); else l[0].removeAttribute("aria-current");
      });
    }
    mark();
    window.addEventListener("hashchange", mark);
    document.body.insertBefore(bar, document.body.firstChild);
    var cur = bar.querySelector("[aria-current]");
    if (cur) bar.scrollLeft = Math.max(0, cur.offsetLeft - 90);
    var d0 = here[0].docs.filter(function (d) { return path.endsWith("/" + file(d)); })[0];
    try {
      localStorage.setItem("hub-last", JSON.stringify({ path: file(d0), titre: multi ? "Matières secondaires" : here[0].nom + ", " + d0.titre }));
    } catch (e) { /* stockage indisponible */ }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build); else build();
}());
