// Copyright (c) 2026 Martial Systems LLC. All rights reserved.
// Mobile menu, the pretend bag counter, the shop filter and the demo inquiry form.
// Nothing here makes a network request. The bag count lives in this browser only.
(function () {
  var btn = document.querySelector(".menu-btn");
  if (btn) {
    btn.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.textContent = open ? "Close" : "Menu";
    });
  }

  // ---- bag ----
  var KEY = "wexmoth-demo-bag";
  function count() { try { return parseInt(localStorage.getItem(KEY) || "0", 10) || 0; } catch (e) { return 0; } }
  function setCount(n) { try { localStorage.setItem(KEY, String(n)); } catch (e) {} paint(n); }
  function paint(n) { document.querySelectorAll("[data-bag-count]").forEach(function (el) { el.textContent = n; }); }
  paint(count());
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("button[data-add]");
    if (!b) return;
    setCount(count() + 1);
    var old = b.textContent;
    b.textContent = "In the bag";
    setTimeout(function () { b.textContent = old; }, 1600);
  });
  document.querySelectorAll("form[data-buy]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      setCount(count() + 1);
      var opt = f.querySelector("input[name=opt]:checked");
      f.querySelector(".status").textContent = "Added to the bag" + (opt ? ": " + opt.value : "") + ". Demo only, there is no checkout.";
    });
  });

  // ---- shop filter ----
  var filt = document.querySelectorAll("button[data-filter]");
  if (filt.length) {
    var groups = document.querySelectorAll("[data-group]");
    var status = document.querySelector("[data-filter-status]");
    filt.forEach(function (b) {
      b.addEventListener("click", function () {
        var g = b.getAttribute("data-filter"), n = 0;
        filt.forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
        groups.forEach(function (s) {
          var show = g === "all" || s.getAttribute("data-group") === g;
          s.hidden = !show;
          if (show) n += s.querySelectorAll(".card").length;
        });
        if (status) status.textContent = g === "all" ? "Showing all " + n + " pieces." : "Showing " + n + " in " + b.textContent + ".";
      });
    });
    // a link to a hidden group (#prints) shows everything again first
    window.addEventListener("hashchange", function () {
      var t = document.getElementById(location.hash.slice(1));
      if (t && t.closest("[hidden]")) filt[0].click();
    });
  }

  // ---- inquiry form ----
  var form = document.getElementById("inquiry-form");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var st = document.getElementById("form-status");
      var name = form.elements.name, email = form.elements.email, missing = [];
      if (!name.value.trim()) missing.push(name);
      if (!email.value.trim() || !email.checkValidity()) missing.push(email);
      [name, email].forEach(function (el) { el.setAttribute("aria-invalid", missing.indexOf(el) > -1 ? "true" : "false"); });
      if (missing.length) { st.textContent = "I need your name and a working email so I can write back."; missing[0].focus(); return; }
      st.textContent = "Thanks, " + name.value.trim().split(" ")[0] + ". This is a demo site, so nothing was sent or saved. On a live site Rory would get this by email.";
      form.reset();
    });
  }
})();
