/* Mobile menu and ?lang=en / ?lang=fr links from older versions of the site. */
(function () {
  var q = new URLSearchParams(location.search).get("lang");
  var onEn = /\/en\/?$/.test(location.pathname);
  if (q === "en" && !onEn) { location.replace(location.pathname.replace(/\/?$/, "/") + "en/" + location.hash); return; }
  if (q === "fr" && onEn) { location.replace(location.pathname.replace(/en\/?$/, "") + location.hash); return; }

  var btn = document.querySelector(".menu"), nav = document.getElementById("nav");
  if (!btn || !nav) return;
  btn.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    btn.setAttribute("aria-expanded", open);
  });
  nav.addEventListener("click", function (e) {
    if (e.target.closest("a")) { nav.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); }
  });
})();
