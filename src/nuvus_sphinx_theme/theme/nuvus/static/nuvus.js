/* NUVUS Sphinx theme: mode switch, navigation, on-this-page, copy buttons. */
(function () {
  "use strict";

  var root = document.documentElement;
  var KEY = "nuvus-mode";
  var media = window.matchMedia("(prefers-color-scheme: dark)");

  /* ---------------------------------------------------------------- */
  /* Light / dark / system                                            */
  /* ---------------------------------------------------------------- */

  function applyMode(mode) {
    var dark = mode === "dark" || (mode === "system" && media.matches);
    root.dataset.mode = mode;
    if (dark) root.dataset.theme = "dark";
    else root.removeAttribute("data-theme");
    document.querySelectorAll("[data-nv-mode]").forEach(function (btn) {
      btn.setAttribute("aria-checked", String(btn.dataset.nvMode === mode));
      btn.tabIndex = btn.dataset.nvMode === mode ? 0 : -1;
    });
  }

  function setMode(mode) {
    try { localStorage.setItem(KEY, mode); } catch (e) { /* private mode */ }
    // Switch every surface at once instead of cross-fading each one.
    root.classList.add("nv-switching");
    applyMode(mode);
    requestAnimationFrame(function () {
      requestAnimationFrame(function () { root.classList.remove("nv-switching"); });
    });
  }

  function initMode() {
    var buttons = Array.prototype.slice.call(document.querySelectorAll("[data-nv-mode]"));
    applyMode(root.dataset.mode || "system");
    buttons.forEach(function (btn, i) {
      btn.addEventListener("click", function () { setMode(btn.dataset.nvMode); });
      btn.addEventListener("keydown", function (event) {
        var step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[event.key];
        if (!step) return;
        event.preventDefault();
        var next = buttons[(i + step + buttons.length) % buttons.length];
        setMode(next.dataset.nvMode);
        next.focus();
      });
    });
    var onChange = function () { if (root.dataset.mode === "system") applyMode("system"); };
    if (media.addEventListener) media.addEventListener("change", onChange);
    else if (media.addListener) media.addListener(onChange);
  }

  /* ---------------------------------------------------------------- */
  /* Navbar shadow on scroll                                          */
  /* ---------------------------------------------------------------- */

  function initNavbar() {
    var bar = document.querySelector(".nv-navbar");
    if (!bar) return;
    var update = function () { bar.classList.toggle("is-scrolled", window.scrollY > 4); };
    update();
    window.addEventListener("scroll", update, { passive: true });
  }

  /* ---------------------------------------------------------------- */
  /* Left navigation: collapsible branches, mobile drawer             */
  /* ---------------------------------------------------------------- */

  var CHEVRON = '<svg class="nv-icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>';

  function initNav() {
    var nav = document.querySelector(".nv-nav");
    if (!nav) return;

    nav.querySelectorAll("li").forEach(function (li) {
      var sub = li.querySelector(":scope > ul");
      var link = li.querySelector(":scope > a");
      if (!sub || !link) return;
      li.classList.add("nv-collapsible");
      if (li.classList.contains("current")) li.classList.add("nv-open");
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "nv-nav__toggle";
      btn.innerHTML = CHEVRON;
      var label = "Toggle " + link.textContent.trim();
      btn.setAttribute("aria-label", label);
      btn.setAttribute("aria-expanded", String(li.classList.contains("nv-open")));
      btn.addEventListener("click", function () {
        var open = li.classList.toggle("nv-open");
        btn.setAttribute("aria-expanded", String(open));
      });
      link.after(btn);
    });

    var current = nav.querySelector("a.current");
    if (current && current.scrollIntoView) {
      var sidebar = document.querySelector(".nv-sidebar");
      var box = current.getBoundingClientRect();
      if (sidebar && box.bottom > window.innerHeight - 48) {
        sidebar.scrollTop = box.top - window.innerHeight / 3;
      }
    }

    var body = document.body;
    var menu = document.querySelector("[data-nv-menu]");
    var close = document.querySelector("[data-nv-close]");
    var scrim = document.querySelector("[data-nv-scrim]");

    function setOpen(open) {
      body.classList.toggle("nv-nav-open", open);
      if (menu) menu.setAttribute("aria-expanded", String(open));
      if (scrim) scrim.hidden = !open;
      if (open && close) close.focus();
      else if (!open && menu) menu.focus({ preventScroll: true });
    }

    if (menu) menu.addEventListener("click", function () { setOpen(true); });
    if (close) close.addEventListener("click", function () { setOpen(false); });
    if (scrim) scrim.addEventListener("click", function () { setOpen(false); });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && body.classList.contains("nv-nav-open")) setOpen(false);
    });
  }

  /* ---------------------------------------------------------------- */
  /* On this page: highlight the section in view                      */
  /* ---------------------------------------------------------------- */

  function initToc() {
    var links = Array.prototype.slice.call(document.querySelectorAll(".nv-toc__nav a[href^='#']"));
    var items = [];
    links.forEach(function (a) {
      var id = decodeURIComponent(a.getAttribute("href").slice(1));
      var section = id && document.getElementById(id);
      if (!section) return;
      var heading = section.querySelector(":scope > h1, :scope > h2, :scope > h3, :scope > h4, :scope > h5, :scope > h6") || section;
      items.push({ link: a, heading: heading });
    });
    if (!items.length) return;

    var current = null;
    var queued = false;
    function update() {
      queued = false;
      var line = (parseFloat(getComputedStyle(root).getPropertyValue("--nv-navbar-height")) || 64) + 96;
      var active = items[0];
      for (var i = 0; i < items.length; i++) {
        if (items[i].heading.getBoundingClientRect().top <= line) active = items[i];
        else break;
      }
      // At the very bottom, the last section is the one being read.
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) {
        active = items[items.length - 1];
      }
      if (active === current) return;
      if (current) current.link.classList.remove("is-active");
      active.link.classList.add("is-active");
      current = active;
    }
    function schedule() {
      if (!queued) { queued = true; requestAnimationFrame(update); }
    }
    update();
    window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("resize", schedule, { passive: true });
  }

  /* ---------------------------------------------------------------- */
  /* Copy buttons on code blocks                                      */
  /* ---------------------------------------------------------------- */

  function initCopy() {
    if (!navigator.clipboard) return;
    document.querySelectorAll("div[class*='highlight-'] > div.highlight").forEach(function (block) {
      var pre = block.querySelector("pre");
      if (!pre) return;
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "nv-copy";
      btn.textContent = "Copy";
      btn.setAttribute("aria-label", "Copy code");
      btn.addEventListener("click", function () {
        var clone = pre.cloneNode(true);
        clone.querySelectorAll(".linenos, .gp, .go").forEach(function (n) { n.remove(); });
        navigator.clipboard.writeText(clone.textContent.replace(/\n$/, "")).then(function () {
          btn.textContent = "Copied";
          btn.classList.add("is-done");
          setTimeout(function () {
            btn.textContent = "Copy";
            btn.classList.remove("is-done");
          }, 1600);
        });
      });
      block.parentNode.appendChild(btn);
    });
  }

  /* ---------------------------------------------------------------- */
  /* "/" focuses search (Sphinx's own shortcut needs a sidebar form)  */
  /* ---------------------------------------------------------------- */

  function initSearchKey() {
    var input = document.querySelector(".nv-search input");
    if (!input) return;
    document.addEventListener("keydown", function (event) {
      if (event.key !== "/" || event.metaKey || event.ctrlKey || event.altKey) return;
      var t = event.target;
      if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
      event.preventDefault();
      input.focus();
    });
  }

  function ready(fn) {
    if (document.readyState !== "loading") fn();
    else document.addEventListener("DOMContentLoaded", fn);
  }

  ready(function () {
    initMode();
    initNavbar();
    initNav();
    initToc();
    initCopy();
    initSearchKey();
  });
})();
