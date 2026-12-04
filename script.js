(function () {
  "use strict";
  var CV = window.CV;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };

  /* ---------- Interface strings ---------- */
  var UI = {
    fr: {
      docTitle: "Hamza Mohamed Mahamoud · Ingénieur en génie civil",
      skip: "Aller au contenu", brandRole: "Ingénieur génie civil",
      navProfile: "Profil", navExpertise: "Expertise", navProjects: "Projets", navCareer: "Parcours", navEducation: "Formation", navContact: "Contact",
      photoAlt: "Portrait de Hamza Mohamed Mahamoud, ingénieur en génie civil",
      cvShort: "CV PDF", heroEyebrow: "Disponible pour missions et collaborations", heroIam: "Je suis",
      heroLead: "Je conçois des bâtiments, je supervise des chantiers et je forme les techniciens du bâtiment de demain, à Djibouti.",
      ctaProjects: "Voir les projets", ctaCv: "Télécharger le CV",
      tbProject: "Projet", tbProjectV: "Villa R+1, façade sud", tbScale: "Échelle", tbSheet: "Planche", tbDrawn: "Dessiné par",
      profileTitle: "Profil", factBase: "Basé à", factDegree: "Diplôme", factDegreeV: "Ingénieur en génie civil, Université de Djibouti",
      factNow: "Aujourd'hui", factNowV: "Enseignant au LIC et concepteur indépendant", factLangs: "Langues", factLangsV: "Français, anglais, somali, arabe",
      expertiseTitle: "Domaines d'expertise", projectsTitle: "Projets choisis",
      fAll: "Tous", fDesign: "Conception", fSite: "Chantier", fRoads: "Routes et VRD", fTeach: "Enseignement", fDigital: "Numérique",
      careerTitle: "Parcours professionnel", now: "En cours",
      educationTitle: "Formation et compétences", degrees: "Diplômes", training: "Formation continue", software: "Logiciels", languages: "Langues", interests: "Centres d'intérêt",
      contactTitle: "Contact", contactBig: "Un projet de construction, une mission ou un poste ? Parlons-en.",
      phone: "Téléphone", address: "Adresse", formTitle: "Écrivez-moi", fName: "Nom", fOrg: "Société ou organisme", fMsg: "Message",
      fSend: "Envoyer le message", fNote: "Le message s'ouvre dans votre application de messagerie.",
      footRole: "Ingénieur en génie civil", backTop: "Haut de page ↑",
      mRole: "Rôle", mYear: "Période", mOpen: "Ouvrir l'application", details: "Voir le détail →", live: "En ligne",
      close: "Fermer", mailSubject: "Contact depuis le portfolio", mailFrom: "De", mailOrg: "Organisme",
      cvFile: "cv/Hamza-Mohamed-Mahamoud-CV-FR.pdf"
    },
    en: {
      docTitle: "Hamza Mohamed Mahamoud · Civil Engineer",
      skip: "Skip to content", brandRole: "Civil engineer",
      navProfile: "Profile", navExpertise: "Expertise", navProjects: "Projects", navCareer: "Career", navEducation: "Education", navContact: "Contact",
      photoAlt: "Portrait of Hamza Mohamed Mahamoud, civil engineer",
      cvShort: "CV PDF", heroEyebrow: "Available for projects and collaborations", heroIam: "I am a",
      heroLead: "I design buildings, supervise construction sites and train tomorrow's building technicians, in Djibouti.",
      ctaProjects: "See the projects", ctaCv: "Download my CV",
      tbProject: "Project", tbProjectV: "Two-storey villa, south elevation", tbScale: "Scale", tbSheet: "Sheet", tbDrawn: "Drawn by",
      profileTitle: "Profile", factBase: "Based in", factDegree: "Degree", factDegreeV: "Civil engineer, University of Djibouti",
      factNow: "Today", factNowV: "Teacher at the LIC and independent designer", factLangs: "Languages", factLangsV: "French, English, Somali, Arabic",
      expertiseTitle: "Areas of expertise", projectsTitle: "Selected projects",
      fAll: "All", fDesign: "Design", fSite: "Site work", fRoads: "Roads and utilities", fTeach: "Teaching", fDigital: "Digital",
      careerTitle: "Career", now: "Current",
      educationTitle: "Education and skills", degrees: "Degrees", training: "Further training", software: "Software", languages: "Languages", interests: "Interests",
      contactTitle: "Contact", contactBig: "A construction project, an assignment or a job offer? Let's talk.",
      phone: "Phone", address: "Address", formTitle: "Write to me", fName: "Name", fOrg: "Company or organisation", fMsg: "Message",
      fSend: "Send message", fNote: "The message opens in your email app.",
      footRole: "Civil Engineer", backTop: "Back to top ↑",
      mRole: "Role", mYear: "Period", mOpen: "Open the app", details: "View details →", live: "Live",
      close: "Close", mailSubject: "Contact from your portfolio", mailFrom: "From", mailOrg: "Organisation",
      cvFile: "cv/Hamza-Mohamed-Mahamoud-CV-EN.pdf"
    }
  };

  /* ---------- Line icons and project figures ---------- */
  var ICONS = {
    plan: '<svg viewBox="0 0 48 48"><path d="M6 6h36v36H6z M6 22h16v20 M22 6v10 M30 22h12 M30 22v8"/><path d="M22 30a8 8 0 018-8"/></svg>',
    beam: '<svg viewBox="0 0 48 48"><path d="M4 16h40v8H4z M10 24v18 M38 24v18 M4 42h12 M32 42h12"/><path d="M8 16l6-8 6 8 6-8 6 8 6-8 6 8"/></svg>',
    road: '<svg viewBox="0 0 48 48"><path d="M16 4L6 44 M32 4l10 40 M24 6v6 M24 18v6 M24 30v6 M24 40v4"/></svg>',
    helmet: '<svg viewBox="0 0 48 48"><path d="M6 34h36v5H6z M9 34a15 15 0 0130 0 M20 19v-6h8v6 M24 13v8"/></svg>',
    calc: '<svg viewBox="0 0 48 48"><path d="M10 4h28v40H10z M15 9h18v9H15z M16 25h2 M23 25h2 M30 25h2 M16 31h2 M23 31h2 M30 31h2 M16 37h2 M23 37h9"/></svg>',
    board: '<svg viewBox="0 0 48 48"><path d="M4 8h40v26H4z M16 34l-4 10 M32 34l4 10 M10 16h14 M10 22h20 M32 14l6 6-6 6"/></svg>'
  };
  var FIGS = {
    villa: '<svg viewBox="0 0 200 140"><path d="M10 120h180"/><path d="M30 120V70h90v50 M120 120V50h50v70"/><path d="M26 70h98 M116 50h58"/><path d="M45 85h22v18H45z M80 85h26v18H80z M132 62h26v22h-26z M88 120V104h18v16"/><path stroke-dasharray="3 3" d="M30 30h140 M30 26v8 M170 26v8"/><text x="100" y="24" text-anchor="middle" font-size="9" stroke="none" fill="currentColor" font-family="monospace">14.60</text></svg>',
    school: '<svg viewBox="0 0 200 140"><path d="M10 120h180"/><path d="M20 120V60h160v60 M14 60l86-36 86 36"/><path d="M36 76h20v16H36z M66 76h20v16H66z M114 76h20v16h-20z M144 76h20v16h-20z M90 120V92h20v28"/><circle cx="100" cy="46" r="7"/><path d="M100 41v5h4"/></svg>',
    statue: '<svg viewBox="0 0 200 140"><path d="M10 124h180"/><path d="M70 124v-14h60v14 M78 110V96h44v14"/><circle cx="100" cy="36" r="9"/><path d="M100 45v28 M100 52l-14 14 M100 52l12 10 M112 62l4 34 M100 73l-8 23 M100 73l6 23"/><path stroke-dasharray="3 3" d="M150 124V24 M146 24h8 M146 124h8"/></svg>',
    grid: '<svg viewBox="0 0 200 140"><path d="M10 20h180v100H10z"/><path d="M10 64h180 M10 76h180 M94 20v100 M106 20v100"/><path d="M30 30h50v24H30z M120 30h50v24h-50z M30 86h50v24H30z M120 86h50v24h-50z"/><path stroke-dasharray="4 3" d="M10 70h180 M100 20v100"/><circle cx="100" cy="70" r="4"/></svg>',
    road: '<svg viewBox="0 0 200 140"><path d="M6 96l34-10h120l34 10"/><path d="M40 86l6-10h108l6 10"/><path d="M46 76h108"/><path stroke-dasharray="6 5" d="M100 76V60"/><path d="M6 110h188"/><path d="M14 96v14 M186 96v14"/><path stroke-dasharray="3 3" d="M46 50h108 M46 46v8 M154 46v8"/><text x="100" y="44" text-anchor="middle" font-size="9" stroke="none" fill="currentColor" font-family="monospace">7.00</text></svg>',
    drain: '<svg viewBox="0 0 200 140"><path d="M10 50h50l10 50h60l10-50h50"/><path d="M60 50v-6 M140 50v-6"/><path d="M76 94h48"/><path d="M78 84q22 8 44 0"/><path d="M30 20l8 14 M50 16l8 14 M150 16l8 14 M170 20l8 14"/><path d="M60 118h80 M60 114v8 M140 114v8"/></svg>',
    gantt: '<svg viewBox="0 0 200 140"><path d="M10 14h180v112H10z M10 32h180 M60 14v112"/><path d="M70 42h50v10H70z M100 60h60v10h-60z M120 78h30v10h-30z M150 96h30v10h-30z"/><path d="M18 47h32 M18 65h32 M18 83h32 M18 101h32"/><path d="M120 52v8 M160 70v8"/></svg>',
    boq: '<svg viewBox="0 0 200 140"><path d="M14 14h172v112H14z M14 34h172 M14 54h172 M14 74h172 M14 94h172 M44 14v112 M120 14v112 M150 14v112"/><path d="M128 110h50" stroke-width="3"/><path d="M22 24h12 M52 24h50 M128 24h14 M158 24h20"/></svg>'
  };

  var lang = "fr";
  function t(k) { return (UI[lang] && UI[lang][k]) || k; }
  function L(o) { return o && typeof o === "object" ? (o[lang] || o.fr) : o; }

  /* ---------- Rendering ---------- */
  function renderStats() {
    $("#stats").innerHTML = CV.stats.map(function (s) {
      return '<li class="reveal"><b><span class="count" data-to="' + s.value + '">0</span><em>' + esc(s.suffix) + "</em></b><span class=\"lbl\">" + esc(L(s.label)) + "</span></li>";
    }).join("");
  }
  function renderServices() {
    $("#services").innerHTML = CV.services.map(function (s, i) {
      return '<article class="svc reveal"><span class="n">0' + (i + 1) + '</span><div class="ico">' + ICONS[s.icon] + "</div><h3>" + esc(L(s.title)) + "</h3><p>" + esc(L(s.text)) + "</p></article>";
    }).join("");
  }
  function renderProjects() {
    $("#projects").innerHTML = CV.projects.map(function (p, i) {
      return '<button type="button" class="proj reveal" data-cat="' + p.cat + '" data-i="' + i + '">' +
        '<span class="fig"><span class="yr">' + esc(p.year) + "</span>" + (p.url ? '<span class="live">' + t("live") + "</span>" : "") + FIGS[p.fig] + "</span>" +
        '<span class="body"><span class="k">' + esc(L(p.kicker)) + "</span><h3>" + esc(L(p.title)) + "</h3><p>" + esc(L(p.text)) + '</p><span class="more">' + t("details") + "</span></span></button>";
    }).join("");
    applyFilter(currentFilter, true);
  }
  function renderTimeline() {
    $("#timeline").innerHTML = CV.experience.map(function (e) {
      return '<li class="tl reveal' + (e.current ? " now" : "") + '"><div class="tl-date">' + esc(L(e.start)) + " – " + esc(L(e.end)) +
        (e.current ? '<br><span class="badge">' + t("now") + "</span>" : "") + "</div>" +
        '<div class="tl-body"><h3>' + esc(L(e.role)) + '</h3><p class="tl-org">' + esc(L(e.org)) + " · " + esc(e.place) + "</p><ul>" +
        L(e.points).map(function (p) { return "<li>" + esc(p) + "</li>"; }).join("") + "</ul></div></li>";
    }).join("");
  }
  function renderEducation() {
    $("#education").innerHTML = CV.education.map(function (e) {
      return '<li><span class="y">' + esc(e.years) + "</span><div><b>" + esc(L(e.title)) + "</b><span>" + esc(L(e.school)) + "</span></div></li>";
    }).join("");
    $("#training").innerHTML = L(CV.training).map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("");
    $("#software").innerHTML = CV.software.map(function (g) {
      return '<div class="soft-row"><span class="g">' + esc(L(g.group)) + '</span><div class="tags">' + g.items.map(function (x) { return '<span class="tag">' + esc(x) + "</span>"; }).join("") + "</div></div>";
    }).join("");
    $("#languages").innerHTML = CV.languages.map(function (l) {
      var d = ""; for (var i = 1; i <= 5; i++) d += '<i class="' + (i <= l.dots ? "on" : "") + '"></i>';
      return "<li><strong>" + esc(L(l.name)) + '</strong><span class="lv">' + esc(L(l.level)) + '<span class="dots" aria-hidden="true">' + d + "</span></span></li>";
    }).join("");
    $("#interests").innerHTML = CV.interests.map(function (x) { return "<li>" + esc(L(x)) + "</li>"; }).join("");
  }

  /* ---------- Language ---------- */
  function setLang(l, initial) {
    lang = UI[l] ? l : "fr";
    document.documentElement.lang = lang;
    document.title = t("docTitle");
    $$("[data-i18n]").forEach(function (el) { el.textContent = t(el.getAttribute("data-i18n")); });
    $$(".lang button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.lang === lang)); });
    $$(".cv-link").forEach(function (a) { a.href = t("cvFile"); });
    $("#motto").textContent = "« " + L(CV.motto).replace(/\.$/, "") + " »";
    if (lang === "en") $("#motto").textContent = "“" + L(CV.motto) + "”";
    $("#summary").textContent = L(CV.summary);
    $("#factLocation").textContent = L(CV.location);
    $("#mClose").setAttribute("aria-label", t("close"));
    $("#portraitImg").alt = t("photoAlt");
    renderStats(); renderServices(); renderProjects(); renderTimeline(); renderEducation();
    observeReveals(); observeCounters();
    restartRoles();
    try { localStorage.setItem("hmm-lang", lang); } catch (e) { /* storage unavailable */ }
    if (!initial) {
      var u = new URL(location.href); u.searchParams.set("lang", lang);
      history.replaceState(null, "", u.pathname + u.search + u.hash);
    }
  }

  /* ---------- Rotating role ---------- */
  var roleTimer = null;
  function restartRoles() {
    clearTimeout(roleTimer);
    var el = $("#roleRot"), roles = L(CV.roles), ri = 0, ci = roles[0].length, del = false;
    el.textContent = roles[0];
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    function tick() {
      var w = roles[ri];
      if (!del) {
        ci++; el.textContent = w.slice(0, ci);
        if (ci >= w.length) { del = true; roleTimer = setTimeout(tick, 2200); return; }
        roleTimer = setTimeout(tick, 55);
      } else {
        ci--; el.textContent = w.slice(0, ci);
        if (ci <= 0) { del = false; ri = (ri + 1) % roles.length; roleTimer = setTimeout(tick, 300); return; }
        roleTimer = setTimeout(tick, 28);
      }
    }
    del = true; roleTimer = setTimeout(tick, 2400);
  }

  /* ---------- Reveal and counters ---------- */
  var revealIO = "IntersectionObserver" in window ? new IntersectionObserver(function (ents) {
    ents.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); revealIO.unobserve(en.target); } });
  }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }) : null;
  function observeReveals() {
    $$(".reveal:not(.in)").forEach(function (el, i) {
      if (!revealIO) { el.classList.add("in"); return; }
      el.style.transitionDelay = (el.parentElement && el.parentElement.children.length > 2 ? Math.min(i % 8, 6) * 60 : 0) + "ms";
      revealIO.observe(el);
    });
  }
  var counted = false;
  function observeCounters() {
    var nums = $$(".count");
    if (counted || !revealIO) { nums.forEach(function (n) { n.textContent = n.dataset.to; }); return; }
    var io = new IntersectionObserver(function (ents) {
      if (!ents.some(function (e) { return e.isIntersecting; })) return;
      io.disconnect(); counted = true;
      nums.forEach(function (n) {
        var to = +n.dataset.to, t0 = performance.now(), dur = 1600;
        (function step(now) {
          var p = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - p, 3);
          n.textContent = Math.round(to * e);
          if (p < 1) requestAnimationFrame(step);
        })(t0);
      });
    }, { threshold: 0.4 });
    io.observe($("#stats"));
  }

  /* ---------- Filters ---------- */
  var currentFilter = "all";
  function applyFilter(f, quiet) {
    currentFilter = f;
    $$("#filters .chip").forEach(function (c) { c.classList.toggle("is-on", c.dataset.filter === f); });
    $$(".proj").forEach(function (p) {
      var show = f === "all" || p.dataset.cat === f;
      p.classList.toggle("is-hidden", !show);
      if (show && !quiet) { p.classList.add("in"); p.animate && p.animate([{ opacity: 0, transform: "translateY(14px)" }, { opacity: 1, transform: "none" }], { duration: 380, easing: "cubic-bezier(.2,.7,.2,1)" }); }
    });
  }
  $("#filters").addEventListener("click", function (e) { var b = e.target.closest(".chip"); if (b) applyFilter(b.dataset.filter); });

  /* ---------- Modal ---------- */
  var modal = $("#modal");
  $("#projects").addEventListener("click", function (e) {
    var card = e.target.closest(".proj"); if (!card) return;
    var p = CV.projects[+card.dataset.i];
    $("#mFig").innerHTML = FIGS[p.fig];
    $("#mKicker").textContent = L(p.kicker);
    $("#mTitle").textContent = L(p.title);
    $("#mText").textContent = L(p.text);
    $("#mRole").textContent = L(p.role);
    $("#mYear").textContent = p.year;
    $("#mTools").innerHTML = p.tools.map(function (x) { return '<span class="tag">' + esc(x) + "</span>"; }).join("");
    var a = $("#mLink"); a.hidden = !p.url; if (p.url) a.href = p.url;
    if (modal.showModal) modal.showModal(); else modal.setAttribute("open", "");
  });
  $("#mClose").addEventListener("click", function () { modal.close ? modal.close() : modal.removeAttribute("open"); });
  modal.addEventListener("click", function (e) { if (e.target === modal) modal.close(); });

  /* ---------- Nav, progress, burger ---------- */
  var burger = $(".burger"), nav = $("#nav");
  burger.addEventListener("click", function () {
    var open = burger.getAttribute("aria-expanded") !== "true";
    burger.setAttribute("aria-expanded", String(open)); nav.classList.toggle("open", open);
  });
  nav.addEventListener("click", function (e) { if (e.target.closest("a")) { burger.setAttribute("aria-expanded", "false"); nav.classList.remove("open"); } });

  var links = $$(".nav a"), secs = links.map(function (a) { return $(a.getAttribute("href")); });
  function onScroll() {
    var h = document.documentElement, max = h.scrollHeight - h.clientHeight;
    $("#progress").style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + "%";
    var y = h.scrollTop + 120, cur = -1;
    secs.forEach(function (s, i) { if (s && s.offsetTop <= y) cur = i; });
    links.forEach(function (a, i) { a.classList.toggle("is-active", i === cur); });
  }
  addEventListener("scroll", onScroll, { passive: true }); onScroll();

  $$(".lang button").forEach(function (b) { b.addEventListener("click", function () { setLang(b.dataset.lang); }); });

  /* ---------- Contact form (mailto) ---------- */
  $("#contactForm").addEventListener("submit", function (e) {
    e.preventDefault();
    var f = e.target, ok = true;
    ["name", "msg"].forEach(function (n) { var el = f.elements[n]; var bad = !el.value.trim(); el.classList.toggle("err", bad); if (bad) ok = false; });
    if (!ok) return;
    var body = f.elements.msg.value.trim() + "\n\n— " + t("mailFrom") + ": " + f.elements.name.value.trim() +
      (f.elements.org.value.trim() ? "\n— " + t("mailOrg") + ": " + f.elements.org.value.trim() : "");
    location.href = "mailto:" + CV.email + "?subject=" + encodeURIComponent(t("mailSubject")) + "&body=" + encodeURIComponent(body);
  });

  /* ---------- Blueprint drawing animation ---------- */
  var bp = $("#blueprint");
  if (bp && bp.querySelectorAll) {
    $$(".ln", bp).forEach(function (p, i) {
      var len = 600; try { len = Math.ceil(p.getTotalLength()) + 2; } catch (e) { }
      p.style.setProperty("--len", len); p.style.setProperty("--d", (i * 0.06).toFixed(2) + "s");
    });
    bp.classList.add("draw");
  }

  $("#year").textContent = new Date().getFullYear();

  /* ---------- Init ---------- */
  var start = "fr";
  try { start = localStorage.getItem("hmm-lang") || start; } catch (e) { }
  var q = new URLSearchParams(location.search).get("lang");
  if (q) start = q;
  else if (!(function () { try { return localStorage.getItem("hmm-lang"); } catch (e) { return null; } })() && /^en\b/i.test(navigator.language || "")) start = "en";
  setLang(start, true);
})();
