/* Menu, the example estimate and the calculator. Every page works without it: links are links, the estimate shows its
   first total, and the calculator says what to enter. */
(function () {
  var d = document, $ = function (s, r) { return (r || d).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var yr = $("#yr"); if (yr) yr.textContent = new Date().getFullYear();

  // Wide menu: opens on click or on hover with a mouse; Escape closes it and gives the focus back.
  var dds = $$(".dd"), hover = window.matchMedia("(hover:hover) and (min-width:1120px)");
  function set(dd, on) { dd.classList.toggle("open", on); $("button", dd).setAttribute("aria-expanded", on ? "true" : "false"); }
  function closeAll(but) { dds.forEach(function (x) { if (x !== but) set(x, false); }); }
  dds.forEach(function (dd) {
    var t, b = $("button", dd);
    b.addEventListener("click", function (e) {
      if (hover.matches && e.detail && dd.classList.contains("open")) return; // the mouse already opened it
      var on = !dd.classList.contains("open"); closeAll(dd); set(dd, on);
    });
    dd.addEventListener("mouseenter", function () { if (hover.matches) { clearTimeout(t); closeAll(dd); set(dd, true); } });
    dd.addEventListener("mouseleave", function () { if (hover.matches) t = setTimeout(function () { set(dd, false); }, 160); });
    dd.addEventListener("focusout", function (e) { if (e.relatedTarget && !dd.contains(e.relatedTarget)) set(dd, false); });
    dd.addEventListener("keydown", function (e) { if (e.key === "Escape" && dd.classList.contains("open")) { set(dd, false); b.focus(); } });
  });
  d.addEventListener("click", function (e) { if (!e.target.closest(".dd")) closeAll(); });

  // Phone menu: keeps the focus inside while open.
  var m = $("#mnav"), open = $("#burger"), shut = $("#mclose");
  if (m && open && shut) {
    var toggle = function (on, keep) {
      m.classList.toggle("open", on); on ? m.removeAttribute("inert") : m.setAttribute("inert", "");
      open.setAttribute("aria-expanded", on ? "true" : "false"); d.documentElement.style.overflow = on ? "hidden" : "";
      if (on) shut.focus(); else if (!keep) open.focus();
    };
    open.addEventListener("click", function () { toggle(true); });
    shut.addEventListener("click", function () { toggle(false); });
    $$("a", m).forEach(function (a) { a.addEventListener("click", function () { toggle(false, true); }); });
    m.addEventListener("keydown", function (e) {
      if (e.key === "Escape") return toggle(false);
      if (e.key !== "Tab") return;
      var f = $$("a[href],button", m), first = f[0], last = f[f.length - 1];
      if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    window.matchMedia("(min-width:1120px)").addEventListener("change", function (e) { if (e.matches && m.classList.contains("open")) toggle(false, true); });
  }

  // The trades strip: the arrows move it by one screenful; it can always be swiped or tabbed through.
  var strip = $(".tr ul"), go = $$("[data-go]");
  if (strip && go.length) {
    var ends = function () { go[0].disabled = strip.scrollLeft < 8; go[1].disabled = strip.scrollLeft > strip.scrollWidth - strip.clientWidth - 8; };
    go.forEach(function (g) { g.addEventListener("click", function () { strip.scrollBy({ left: +g.getAttribute("data-go") * strip.clientWidth * 0.8, behavior: window.matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); }); });
    strip.addEventListener("scroll", ends, { passive: true }); window.addEventListener("resize", ends); ends();
  }

  // Monthly or yearly: changes every plan card and every sign-up link. Without scripts the cards show both prices.
  var bill = $("#bill");
  if (bill) {
    var pick = function (iv) {
      var y = iv === "annual";
      $$("[data-iv]", bill).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-iv") === iv ? "true" : "false"); });
      $$("[data-plan]").forEach(function (c) {
        var m = c.getAttribute("data-m"), yr = c.getAttribute("data-y");
        $("[data-amt]", c).textContent = y ? yr : m; $("[data-per]", c).textContent = y ? "CAD for the year" : "CAD a month";
        $("[data-alt]", c).textContent = y ? "or " + m + " CAD a month" : "or " + yr + " CAD for the year, paid up front: two months free";
      });
      $$('a[href*="/start?plan="]').forEach(function (a) { var u = new URL(a.href); if (y) u.searchParams.set("interval", "annual"); else u.searchParams.delete("interval"); a.href = u.href; });
      $("#bill-note").textContent = y ? "One payment up front, and two months free." : "";
    };
    $$("[data-iv]", bill).forEach(function (b) { b.addEventListener("click", function () { pick(b.getAttribute("data-iv")); }); });
    bill.hidden = false; if (/[?&]interval=(annual|yearly)\b/.test(location.search)) pick("annual");
  }

  // Everything in a plan: side by side on a computer, the three lists open and close together, so they can be compared.
  var lists = $$(".plans.three .inc-all"), wide = window.matchMedia("(min-width:960px)");
  lists.forEach(function (l) { l.addEventListener("toggle", function () { if (wide.matches) lists.forEach(function (x) { if (x.open !== l.open) x.open = l.open; }); }); });

  // "What a job made" has a page of its own now. A # never reaches the server, so the old address is sent on from here.
  if (/\/features\/invoices(\.html)?$/.test(location.pathname) && location.hash === "#what-it-made") location.replace("job-profit");

  // A link to one question (faq#number-if-i-leave) opens that question.
  var openSpot = function () {
    var id = location.hash.slice(1), q = id && d.getElementById(id);
    if (q && q.tagName === "DETAILS" && !q.open) { q.open = true; q.scrollIntoView(); }
  };
  window.addEventListener("hashchange", openSpot); openSpot();
  // The type arrives while the page is still moving to a section, so the place is set again once everything is in.
  // Not if you've started to move the page yourself.
  var spot = decodeURIComponent(location.hash.slice(1)), land = spot && (d.getElementById(spot) || d.getElementsByName(spot)[0]), moved = false;
  if (land) {
    ["wheel", "touchstart", "keydown", "pointerdown"].forEach(function (e) { window.addEventListener(e, function () { moved = true; }, { once: true, passive: true }); });
    var toSpot = function () { if (!moved) land.scrollIntoView({ behavior: "instant", block: "start" }); };
    var settled = function () { toSpot(); if (d.fonts) d.fonts.ready.then(function () { requestAnimationFrame(toSpot); }); };
    if (d.readyState === "complete") settled(); else window.addEventListener("load", settled);
  }
  // On a phone the contents of an article start closed, so the text comes first.
  var toc = $(".toc"); if (toc && window.matchMedia("(max-width:999px)").matches) toc.open = false;

  // The example estimate. Whole cents, 5% GST on every line.
  var valve = $("#valve");
  if (valve) {
    var cents = function (c) { return "$" + (c / 100).toLocaleString("en-CA", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
    var total = function () {
      var sub = 318000 + 37500 + (valve.checked ? 64500 : 0), gst = Math.round(sub * 0.05);
      $("#est-gst").textContent = cents(gst); $("#est-total").textContent = cents(sub + gst); $("#est-ok").textContent = cents(sub + gst);
    };
    valve.addEventListener("change", total); total();
  }

  // The calculator: whole jobs, rounded up; nothing shown for an empty, zero or broken amount.
  var keep = $("#keep"), ans = $("#ans");
  if (keep && ans) {
    var work = function () {
      var p = $('input[name="mplan"]:checked'), k = parseFloat(String(keep.value).replace(/[$,\s]/g, ""));
      if (!(k > 0) || !isFinite(k)) { ans.textContent = "Enter an amount to see the answer."; return; }
      var n = Math.ceil(+p.value / k - 1e-9), left = Math.round((n * k - p.value) * 100) / 100;
      var money = function (x) { return "$" + x.toLocaleString("en-CA", x % 1 ? { minimumFractionDigits: 2, maximumFractionDigits: 2 } : {}); };
      ans.innerHTML = "<b>" + (n === 1 ? "Just one extra job" : n.toLocaleString("en-CA") + " extra jobs") + " a month.</b> <span>That would cover your " +
        money(+p.value) + " subscription" + (left > 0 ? " with " + money(left) + " left over." : ".") + "</span>";
    };
    keep.addEventListener("input", work); $$('input[name="mplan"]').forEach(function (r) { r.addEventListener("change", work); }); work();
  }
})();
