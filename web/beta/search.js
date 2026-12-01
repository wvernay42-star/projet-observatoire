// Recherche globale de l'Observatoire : une loupe dans la barre du haut, qui ouvre une fenêtre de recherche
// (personnalités, candidats, partis, sujets). Index : /donnees/recherche.json, chargé à la première ouverture.
(function () {
  var bar = document.querySelector("nav.subnav");
  if (!bar || !window.fetch) return;
  var ICON = '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><line x1="16.5" y1="16.5" x2="21" y2="21"/></svg>';
  var btn = document.createElement("button");
  // Dans la barre d'onglets, à droite (hors de #nav, que l'app redessine) : la barre du haut est pleine sur mobile.
  btn.type = "button"; btn.className = "search-btn"; btn.title = "Rechercher une personnalité, un parti, un sujet (touche /)";
  btn.setAttribute("aria-label", "Rechercher"); btn.innerHTML = ICON + '<span>Rechercher</span>';
  bar.appendChild(btn);

  var dlg = document.createElement("dialog");
  dlg.className = "gsearch"; dlg.setAttribute("aria-label", "Recherche");
  dlg.innerHTML = '<form method="dialog" class="gs-box"><div class="gs-row">' + ICON +
    '<input type="search" class="gs-input" placeholder="Une personnalité, un parti, un sujet…" aria-label="Rechercher" autocomplete="off">' +
    '<button class="gs-close" value="close" aria-label="Fermer">Fermer</button></div><ul class="gs-results" role="listbox"></ul>' +
    '<p class="gs-empty" hidden>Aucun résultat. Essayez un nom de famille ou le sigle d\'un parti.</p></form>';
  document.body.appendChild(dlg);
  var input = dlg.querySelector(".gs-input"), list = dlg.querySelector(".gs-results"), empty = dlg.querySelector(".gs-empty");
  var index = null, active = -1;
  var norm = function (s) { return String(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); };

  function render() {
    var q = norm(input.value.trim());
    list.innerHTML = ""; active = -1;
    if (!index) return;
    var items = index.map(function (it) {
      var t = norm(it.t), score = !q ? 0 : t.indexOf(q) === 0 ? 3 : t.split(/[\s-]+/).some(function (w) { return w.indexOf(q) === 0; }) ? 2 : (t + " " + norm(it.k)).indexOf(q) !== -1 ? 1 : -1;
      return { it: it, score: q ? score : (it.top ? 1 : -1) };
    }).filter(function (x) { return x.score >= 0; })
      .sort(function (a, b) { return b.score - a.score || (b.it.n || 0) - (a.it.n || 0); }).slice(0, 12);
    empty.hidden = !q || items.length > 0;
    items.forEach(function (x, i) {
      var li = document.createElement("li"), a = document.createElement("a");
      a.href = x.it.u; a.setAttribute("role", "option"); a.id = "gs-" + i;
      a.innerHTML = '<span class="gs-t"></span><span class="gs-k"></span>';
      a.firstChild.textContent = x.it.t;
      a.lastChild.textContent = x.it.k + (x.it.n ? " · " + x.it.n + " vérif." : "");
      li.appendChild(a); list.appendChild(li);
    });
  }
  function move(d) {
    var links = list.querySelectorAll("a"); if (!links.length) return;
    active = (active + d + links.length) % links.length;
    links.forEach(function (l, i) { l.classList.toggle("on", i === active); });
    links[active].scrollIntoView({ block: "nearest" });
  }
  function open() {
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
    input.value = ""; input.focus();
    if (index) { render(); return; }
    fetch("/donnees/recherche.json").then(function (r) { return r.json(); }).then(function (d) { index = d; render(); }).catch(function () {});
  }
  btn.addEventListener("click", open);
  input.addEventListener("input", render);
  input.addEventListener("keydown", function (e) {
    if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
    else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
    else if (e.key === "Enter") { e.preventDefault(); var l = list.querySelectorAll("a"); var t = l[active >= 0 ? active : 0]; if (t) location.href = t.href; }
  });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "/" && !/input|textarea|select/i.test((document.activeElement || {}).tagName || "")) { e.preventDefault(); open(); }
  });
})();
