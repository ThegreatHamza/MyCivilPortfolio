#!/usr/bin/env python3
"""Build the whole site and both CVs from data/cv.json.

Usage:  python3 tools/build.py            (pages + PDFs)
        python3 tools/build.py --no-pdf   (pages only)

Writes:
  index.html                      French page (default language)
  en/index.html                   English page
  cv/Hamza-Mohamed-Mahamoud-CV-FR.pdf, cv/Hamza-Mohamed-Mahamoud-CV-EN.pdf  (A4, one page)
Needs Google Chrome or Chromium for the PDFs.
"""
import html, json, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data" / "cv.json").read_text(encoding="utf-8"))
E = html.escape
SITE = "https://" + D["site"]
UPDATED = {"fr": "décembre 2026", "en": "December 2026"}


def L(o, lang):
    return o[lang] if isinstance(o, dict) else o


UI = {
    "fr": dict(
        title="Hamza Mohamed Mahamoud, ingénieur en génie civil à Djibouti",
        desc="Ingénieur en génie civil à Djibouti : plans de plus de 82 villas, supervision de chantier, routes et VRD, étude de prix et enseignement du gros œuvre au LIC.",
        skip="Aller au contenu", menu="Menu", cv="CV (PDF)", cv_long="Télécharger mon CV (PDF)", wa="Écrire sur WhatsApp",
        role_html="Ingénieur en génie civil à <b>Djibouti</b>. Concepteur de villas, enseignant du gros œuvre.",
        lede="Je dessine des villas, je supervise des chantiers et je forme les futurs techniciens du bâtiment. Depuis 2021, j'ai conçu les plans de plus de 82 villas à Djibouti.",
        avail="Disponible pour un poste, une mission ou un projet de construction",
        nav=[("profile", "Profil"), ("villas", "Villas"), ("projects", "Projets"), ("experience", "Parcours"), ("contact", "Contact")],
        tb_title="Villa F5 en R+1, plan du rez-de-chaussée", tb_sub="Exemple type de mes plans",
        tb=[("Dessiné par", "H. Mohamed Mahamoud"), ("Échelle", "Sans échelle"), ("Lieu", "Djibouti"), ("Planche", "A-00")],
        s_profile="Profil", s_profile_p="Sept ans entre le bureau d'études, le chantier et la salle de classe.",
        portrait="Hamza Mohamed Mahamoud, Balbala, Djibouti", services="Domaines d'expertise",
        s_villas="Villas", s_villas_p=None, villas_note="Plans simplifiés pour le web. Chaque projet réel est dessiné pour son terrain et son client.",
        bedrooms="chambres", bedroom="chambre", lvl={"rdc": "Rez-de-chaussée", "etage": "Étage"},
        s_projects="Projets", s_projects_p="Chantiers, études et outils numériques, du plus récent au plus ancien.",
        th=("Année", "Projet", "Mission", "Outils"), live="Ouvrir l'application", seeplans="Voir les plans types",
        s_exp="Parcours", s_exp_p="Expérience professionnelle et stages.",
        s_skills="Formation et compétences", degrees="Diplômes", training="Formation continue", software="Logiciels",
        languages="Langues", interests="Centres d'intérêt",
        s_contact="Contact", s_contact_p="Réponse rapide par WhatsApp ou par e-mail.",
        big="Un projet de construction, une mission ou un poste à pourvoir ? Parlons-en.",
        c_email="E-mail", c_phone="Téléphone et WhatsApp", c_place="Adresse", c_cv="CV", c_github="GitHub",
        cv_fr="Version française (PDF)", cv_en="English version (PDF)",
        updated="Mis à jour en", other="English", other_short="EN", here="FR",
        areas="m²", dec=",",
        rooms=dict(sejour="Séjour", sejourSam="Séjour / salle à manger", cuisine="Cuisine", sdb="Salle d'eau", wc="WC",
                   escalier="Escalier", entree="Entrée", couloir="Dégagement", terrasse="Terrasse",
                   ch1="Chambre 1", ch2="Chambre 2", ch3="Chambre 3", ch4="Chambre 4"),
        nomen=["Villas conçues", "Années d'expérience", "Employeurs et structures", "Logiciels maîtrisés"],
        cvL=dict(profile="Profil", exp="Expérience professionnelle", edu="Formation", contact="Contact", langs="Langues",
                 soft="Logiciels", training="Formation continue", interests="Centres d'intérêt",
                 expertise="Domaines d'expertise", portfolio="Plans et projets en ligne"),
    ),
    "en": dict(
        title="Hamza Mohamed Mahamoud, civil engineer in Djibouti",
        desc="Civil engineer in Djibouti: plans for more than 82 villas, site supervision, roads and utilities, cost estimating and teaching structural works.",
        skip="Skip to content", menu="Menu", cv="CV (PDF)", cv_long="Download my CV (PDF)", wa="Message on WhatsApp",
        role_html="Civil engineer in <b>Djibouti</b>. Villa designer and structural works teacher.",
        lede="I design villas, supervise building sites and train the next generation of building technicians. Since 2021 I have drawn the plans for more than 82 villas in Djibouti.",
        avail="Available for a job, an assignment or a construction project",
        nav=[("profile", "Profile"), ("villas", "Villas"), ("projects", "Projects"), ("experience", "Experience"), ("contact", "Contact")],
        tb_title="F5 villa, G+1, ground floor plan", tb_sub="A typical example of my drawings",
        tb=[("Drawn by", "H. Mohamed Mahamoud"), ("Scale", "Not to scale"), ("Location", "Djibouti"), ("Sheet", "A-00")],
        s_profile="Profile", s_profile_p="Seven years between the design office, the building site and the classroom.",
        portrait="Hamza Mohamed Mahamoud, Balbala, Djibouti", services="Areas of expertise",
        s_villas="Villas", s_villas_p=None, villas_note="Plans simplified for the web. Every real project is drawn for its own plot and client.",
        bedrooms="bedrooms", bedroom="bedroom", lvl={"rdc": "Ground floor", "etage": "First floor"},
        s_projects="Projects", s_projects_p="Building sites, studies and digital tools, newest first.",
        th=("Year", "Project", "Role", "Tools"), live="Open the app", seeplans="See the typical plans",
        s_exp="Experience", s_exp_p="Professional experience and internships.",
        s_skills="Education and skills", degrees="Degrees", training="Further training", software="Software",
        languages="Languages", interests="Interests",
        s_contact="Contact", s_contact_p="Fastest reply on WhatsApp or by email.",
        big="A construction project, an assignment or a job opening? Let's talk.",
        c_email="Email", c_phone="Phone and WhatsApp", c_place="Address", c_cv="CV", c_github="GitHub",
        cv_fr="Version française (PDF)", cv_en="English version (PDF)",
        updated="Updated", other="Français", other_short="FR", here="EN",
        areas="m²", dec=".",
        rooms=dict(sejour="Living room", sejourSam="Living / dining", cuisine="Kitchen", sdb="Bathroom", wc="WC",
                   escalier="Stairs", entree="Entrance", couloir="Hallway", terrasse="Terrace",
                   ch1="Bedroom 1", ch2="Bedroom 2", ch3="Bedroom 3", ch4="Bedroom 4"),
        nomen=["Villas designed", "Years of experience", "Employers and organisations", "Software tools mastered"],
        cvL=dict(profile="Profile", exp="Professional experience", edu="Education", contact="Contact", langs="Languages",
                 soft="Software", training="Further training", interests="Interests",
                 expertise="Areas of expertise", portfolio="Plans and projects online"),
    ),
}

ICONS = {  # 32x32 line symbols, drawn like plan symbols
    "plan": '<rect x="4" y="5" width="24" height="22"/><path d="M4 15h11v12M15 5v6M21 15h7"/>',
    "beam": '<path d="M3 11h26v6H3zM6 17v10M26 17v10M3 27h6M23 27h6M8 11l4 6M14 11l4 6M20 11l4 6"/>',
    "road": '<path d="M11 3 5 29M21 3l6 26M16 5v4M16 14v4M16 23v4"/>',
    "helmet": '<path d="M5 21a11 11 0 0 1 22 0M3 21h26v4H3zM13 10V6h6v4"/>',
    "calc": '<rect x="7" y="3" width="18" height="26"/><path d="M10 7h12v6H10zM11 18h2M15 18h2M19 18h2M11 23h2M15 23h2M19 23h2"/>',
    "board": '<rect x="4" y="5" width="24" height="16"/><path d="M10 21l-3 8M22 21l3 8M9 11h9M9 15h14"/>',
}
SVG_I = lambda k: f'<svg viewBox="0 0 32 32" aria-hidden="true">{ICONS[k]}</svg>'
ICO = {
    "pdf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 .8a4 4 0 0 1-1.8-1.8l.8-1-1-2z"/></svg>',
}


def num(x, lang):
    s = f"{x:.2f}"
    return s.replace(".", ",") if lang == "fr" else s


# ---------------------------------------------------------------- floor plans
def plan_svg(plan, lang, uid, cls="plan", dims=True, label=None):
    S, M = 20, 30 if dims else 8
    W, H = plan["w"] * S, plan["h"] * S
    vw, vh = W + M + 8, H + M + 8
    ox, oy = M, M
    R = UI[lang]["rooms"]
    out = [f'<svg class="{cls}" viewBox="0 0 {vw} {vh}" role="img" aria-label="{E(label or "")}">',
           f'<defs><pattern id="h{uid}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
           f'<line x1="0" y1="0" x2="0" y2="6" stroke="#9aa5a0" stroke-width="1"/></pattern></defs>']
    for r in plan["rooms"]:
        x, y, w, h = ox + r["x"] * S, oy + r["y"] * S, r["w"] * S, r["h"] * S
        if r["k"] == "terrasse":
            out.append(f'<rect class="terr" x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#h{uid})"/>')
        if r["k"] == "escalier":
            steps = int(r["h"] / 0.3)
            for i in range(1, steps):
                yy = y + i * h / steps
                out.append(f'<line class="stair" x1="{x}" y1="{yy:.1f}" x2="{x + w}" y2="{yy:.1f}"/>')
        out.append(f'<rect class="room" x="{x}" y="{y}" width="{w}" height="{h}"/>')
    for r in plan["rooms"]:
        if r["k"] == "escalier":
            continue
        x, y, w, h = ox + r["x"] * S, oy + r["y"] * S, r["w"] * S, r["h"] * S
        cx, cy = x + w / 2, y + h / 2
        name = R.get(r["k"], r["k"])
        small = w < 70
        fs = ' style="font-size:6px"' if small else ""
        area = r["w"] * r["h"]
        out.append(f'<text class="lbl" x="{cx:.1f}" y="{cy - (1 if h > 50 else -2):.1f}"{fs}>{E(name)}</text>')
        if h > 50 and r["k"] != "couloir":
            a = f"{area:.1f}".replace(".", UI[lang]["dec"])
            out.append(f'<text class="area" x="{cx:.1f}" y="{cy + 8:.1f}">{a} m²</text>')
    out.append(f'<rect class="wall" x="{ox}" y="{oy}" width="{W}" height="{H}"/>')
    if dims:
        y0 = oy - 16
        out.append(f'<path class="dim" d="M{ox} {y0}H{ox + W}M{ox} {oy - 4}V{y0 - 5}M{ox + W} {oy - 4}V{y0 - 5}"/>')
        out.append(f'<path class="tick" d="M{ox - 3} {y0 + 3}l6 -6M{ox + W - 3} {y0 + 3}l6 -6"/>')
        out.append(f'<text class="dimt" x="{ox + W / 2}" y="{y0 - 4}">{num(plan["w"], lang)}</text>')
        x0 = ox - 16
        out.append(f'<path class="dim" d="M{x0} {oy}V{oy + H}M{ox - 4} {oy}H{x0 - 5}M{ox - 4} {oy + H}H{x0 - 5}"/>')
        out.append(f'<path class="tick" d="M{x0 - 3} {oy + 3}l6 -6M{x0 - 3} {oy + H + 3}l6 -6"/>')
        out.append(f'<text class="dimt" x="{x0 - 4}" y="{oy + H / 2}" transform="rotate(-90 {x0 - 4} {oy + H / 2})">{num(plan["h"], lang)}</text>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- page
def page(lang):
    T = UI[lang]
    pre = "" if lang == "fr" else "../"
    other_href = "en/" if lang == "fr" else "../"
    url = SITE + ("/" if lang == "fr" else "/en/")
    cv_here = f'{pre}cv/Hamza-Mohamed-Mahamoud-CV-{lang.upper()}.pdf'
    wa_text = ("Bonjour Hamza, je vous contacte depuis votre portfolio." if lang == "fr"
               else "Hello Hamza, I am contacting you from your portfolio.")
    wa = D["whatsapp"] + "?text=" + wa_text.replace(" ", "%20").replace(",", "%2C")

    first, *rest = D["name"].split(" ")
    name_html = f'<span>{E(first)} {E(rest[0])}</span><span>{E(" ".join(rest[1:]))}</span>'

    hero_plan = plan_svg(D["villas"]["types"][0]["plans"][0], lang, "hero", cls="plan plan-hero",
                         label=T["tb_title"])
    tb = "".join(f"<div><small>{E(k)}</small><strong>{E(v)}</strong></div>" for k, v in T["tb"])
    nomen = "".join(f'<div><b>{s["value"]}{s["suffix"]}</b><span>{E(T["nomen"][i])}</span></div>'
                    for i, s in enumerate(D["stats"]))

    services = "".join(f'<li>{SVG_I(s["icon"])}<div><h3>{E(L(s["title"], lang))}</h3><p>{E(L(s["text"], lang))}</p></div></li>'
                       for s in D["services"])

    V = D["villas"]
    places = "".join(
        f'<li>{E(L(p["name"], lang))}{f" <b>{p["count"]}</b>" if p.get("count") else ""}</li>' for p in V["places"])
    villas = []
    for t in V["types"]:
        figs = "".join(
            f'<figure>{plan_svg(p, lang, t["id"] + p["lvl"], label=L(t["title"], lang) + ", " + T["lvl"][p["lvl"]])}'
            f'<figcaption>{T["lvl"][p["lvl"]]}</figcaption></figure>' for p in t["plans"])
        lv = t["levels"] if lang == "fr" else t["levelsEn"]
        bd = f'{t["bedrooms"]} {T["bedrooms"] if t["bedrooms"] > 1 else T["bedroom"]}'
        villas.append(
            f'<article class="villa"><div class="drawings">{figs}</div><div class="tb"><div class="code">{t["code"]}</div>'
            f'<div><h3>{E(L(t["title"], lang))}</h3><p>{E(L(t["text"], lang))}</p></div>'
            f'<div class="meta">{E(lv)}<br>{E(bd)}</div></div></article>')

    rows = []
    def start(p):  # newest first; undated work (LIC grandstand) sits with the 2021 teaching post
        y = p.get("year", "")[:4]
        return int(y) if y.isdigit() else 2021
    for p in sorted(D["projects"], key=start, reverse=True):
        link = ""
        if p.get("url"):
            link = f'<a class="live" href="{p["url"]}" rel="noopener">{T["live"]}</a>'
        elif p.get("anchor"):
            link = f'<a class="live" href="#villas">{T["seeplans"]}</a>'
        rows.append(
            f'<tr><td class="yr">{E(p.get("year", ""))}</td><td><h3>{E(L(p["title"], lang))}</h3>'
            f'<span class="kick">{E(L(p["kicker"], lang))}</span><p>{E(L(p["text"], lang))}</p>{link}</td>'
            f'<td class="role">{E(L(p["role"], lang))}</td><td class="tools">{E(", ".join(p["tools"]))}</td></tr>')

    exp = "".join(
        f'<li class="{"now" if e.get("current") else ""}"><div class="when">{E(L(e["start"], lang))} – {E(L(e["end"], lang))}</div>'
        f'<div><h3>{E(L(e["role"], lang))}</h3><p class="org">{E(L(e["org"], lang))}, {E(e["place"])}</p>'
        f'<ul>{"".join(f"<li>{E(x)}</li>" for x in L(e["points"], lang))}</ul></div></li>' for e in D["experience"])
    degs = "".join(f'<div class="deg"><em>{E(e["years"])}</em><b>{E(L(e["title"], lang))}</b><span>{E(L(e["school"], lang))}</span></div>'
                   for e in D["education"])
    training = "".join(f"<li>{E(x)}</li>" for x in L(D["training"], lang))
    soft = "".join(f'<dt>{E(L(g["group"], lang))}</dt><dd>{E(", ".join(g["items"]))}</dd>' for g in D["software"])
    langs = "".join(f'<li>{E(L(l["name"], lang))} <span>{E(L(l["level"], lang))}</span></li>' for l in D["languages"])
    interests = "".join(f"<li>{E(L(x, lang))}</li>" for x in D["interests"])
    nav = "".join(f'<a href="#{i}"><span>A-0{n + 1}</span>{E(t)}</a>' for n, (i, t) in enumerate(T["nav"]))
    nos = {k: f"A-0{n + 1}" for n, (k, _) in enumerate(T["nav"])}

    ld = {"@context": "https://schema.org", "@type": "Person", "name": D["name"], "jobTitle": L(D["title"], lang),
          "email": "mailto:" + D["email"], "telephone": D["phoneHref"], "url": url, "image": SITE + "/img/hamza-portrait.jpg",
          "address": {"@type": "PostalAddress", "addressLocality": "Balbala", "addressCountry": "DJ"},
          "alumniOf": "Université de Djibouti", "sameAs": [D["github"]],
          "knowsLanguage": ["fr", "en", "so", "ar"]}

    def head(no, hid, title, p=None):
        sub = f"<p>{E(p)}</p>" if p else ""
        return f'<div class="sheet-head"><span class="sheet-no">{no}</span><h2 id="{hid}-t">{E(title)}</h2>{sub}</div>'

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(T["title"])}</title>
<meta name="description" content="{E(T["desc"])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="fr" href="{SITE}/"><link rel="alternate" hreflang="en" href="{SITE}/en/"><link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="profile"><meta property="og:title" content="{E(T["title"])}"><meta property="og:description" content="{E(T["desc"])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/img/hamza-og.jpg"><meta property="og:locale" content="{"fr_FR" if lang == "fr" else "en_US"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#eef1ee">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{pre}fonts/barlow-condensed-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}styles.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{T["skip"]}</a>
<header class="top"><div class="wrap">
  <a class="mark" href="#top" aria-label="{E(D["name"])}"><svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="1" y="1" width="26" height="26"/><path d="M1 14h14V27M15 1v7M20 14h7"/></svg>{E(D["shortName"])}</a>
  <button class="menu" aria-expanded="false" aria-controls="nav">{T["menu"]}</button>
  <nav class="nav" id="nav" aria-label="Navigation">{nav}</nav>
  <div class="lang" aria-label="Langue / Language"><span aria-current="true">{T["here"]}</span><a href="{other_href}" hreflang="{"en" if lang == "fr" else "fr"}" lang="{"en" if lang == "fr" else "fr"}" title="{T["other"]}">{T["other_short"]}</a></div>
</div></header>

<main id="main">
<section class="hero" id="top" aria-label="{E(D["name"])}">
  <div class="wrap">
    <div>
      <h1>{name_html}</h1>
      <p class="role">{T["role_html"]}</p>
      <p class="lede">{E(T["lede"])}</p>
      <div class="actions">
        <a class="btn solid" href="{cv_here}" download>{ICO["pdf"]}{T["cv_long"]}</a>
        <a class="btn line" href="{wa}" rel="noopener">{ICO["wa"]}{T["wa"]}</a>
      </div>
      <p class="avail"><i></i>{T["avail"]}</p>
    </div>
    <div class="sheetframe">
      <div class="grid">{hero_plan}</div>
      <div class="titleblock"><div><small>{E(T["tb_sub"])}</small><span class="big">{E(T["tb_title"])}</span></div>{tb}</div>
    </div>
  </div>
  <div class="schedule"><div class="wrap">{nomen}</div></div>
</section>

<section class="sheet" id="profile" aria-labelledby="profile-t"><div class="wrap">
  {head(nos["profile"], "profile", T["s_profile"], T["s_profile_p"])}
  <div class="profile">
    <figure class="portrait"><img src="{pre}img/hamza-portrait.webp" width="880" height="1100" alt="{E(D["name"])}" loading="lazy"><figcaption>{E(T["portrait"])}</figcaption></figure>
    <div>
      <p class="summary">{E(L(D["summary"], lang))}</p>
      <ul class="services" aria-label="{E(T["services"])}">{services}</ul>
    </div>
  </div>
</div></section>

<section class="sheet" id="villas" aria-labelledby="villas-t"><div class="wrap">
  {head(nos["villas"], "villas", T["s_villas"], L(V["intro"], lang))}
  <ul class="places">{places}</ul>
  <div class="villas">{"".join(villas)}</div>
  <p class="note">{E(T["villas_note"])}</p>
</div></section>

<section class="sheet" id="projects" aria-labelledby="projects-t"><div class="wrap">
  {head(nos["projects"], "projects", T["s_projects"], T["s_projects_p"])}
  <table class="register"><thead><tr>{"".join(f"<th>{E(h)}</th>" for h in T["th"])}</tr></thead><tbody>{"".join(rows)}</tbody></table>
</div></section>

<section class="sheet" id="experience" aria-labelledby="experience-t"><div class="wrap">
  {head(nos["experience"], "experience", T["s_exp"], T["s_exp_p"])}
  <ol class="timeline">{exp}</ol>
  <div class="cols" id="skills" style="margin-top:3rem">
    <div><h3>{T["degrees"]}</h3>{degs}</div>
    <div><h3>{T["software"]}</h3><dl class="soft">{soft}</dl><h3 style="margin-top:2rem">{T["training"]}</h3><ul class="plain">{training}</ul></div>
    <div><h3>{T["languages"]}</h3><ul class="plain langs">{langs}</ul><h3 style="margin-top:2rem">{T["interests"]}</h3><ul class="plain">{interests}</ul></div>
  </div>
</div></section>

<section class="sheet contact" id="contact" aria-labelledby="contact-t"><div class="wrap">
  {head(nos["contact"], "contact", T["s_contact"], T["s_contact_p"])}
  <div class="contact-grid">
    <div>
      <p class="big">{E(T["big"])}</p>
      <div class="actions">
        <a class="btn solid" href="{wa}" rel="noopener">{ICO["wa"]}{T["wa"]}</a>
        <a class="btn line" href="mailto:{D["email"]}">{E(D["email"])}</a>
      </div>
    </div>
    <ul class="cards">
      <li><small>{T["c_phone"]}</small><a href="tel:{D["phoneHref"]}">{E(D["phone"])}</a></li>
      <li><small>{T["c_email"]}</small><a href="mailto:{D["email"]}">{E(D["email"])}</a></li>
      <li><small>{T["c_place"]}</small><span>{E(L(D["location"], lang))}</span></li>
      <li><small>{T["c_cv"]}</small><span><a href="{pre}cv/Hamza-Mohamed-Mahamoud-CV-FR.pdf" download>{T["cv_fr"]}</a><br><a href="{pre}cv/Hamza-Mohamed-Mahamoud-CV-EN.pdf" download>{T["cv_en"]}</a></span></li>
      <li><small>{T["c_github"]}</small><a href="{D["github"]}" rel="noopener">github.com/ThegreatHamza</a></li>
    </ul>
  </div>
</div></section>
</main>
<footer class="foot"><div class="wrap"><span>© 2026 {E(D["name"])}</span><span>{T["updated"]} {UPDATED[lang]}</span></div></footer>
<script src="{pre}script.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- CV (A4)
def cv_html(lang):
    T = UI[lang]; C = T["cvL"]
    fonts = (ROOT / "fonts").as_uri()
    exp = "".join(
        f'<div class="job"><div class="jt"><h3>{E(L(e["role"], lang))}</h3><span>{E(L(e["start"], lang))} – {E(L(e["end"], lang))}</span></div>'
        f'<p class="org">{E(L(e["org"], lang))}, {E(e["place"])}</p>'
        f'<ul>{"".join(f"<li>{E(x)}</li>" for x in L(e["points"], lang))}</ul></div>' for e in D["experience"])
    edu = "".join(f'<div class="edu"><span>{E(e["years"])}</span><div><b>{E(L(e["title"], lang))}</b><p class="org">{E(L(e["school"], lang))}</p></div></div>'
                  for e in D["education"])
    expertise = "".join(f"<li>{E(L(s['title'], lang))}</li>" for s in D["services"])
    soft = "".join(f'<p><i>{E(L(g["group"], lang))}</i> {E(", ".join(g["items"]))}</p>' for g in D["software"])
    langs = "".join(f'<p class="ln">{E(L(l["name"], lang))} <i>{E(L(l["level"], lang))}</i></p>' for l in D["languages"])
    training = "".join(f"<li>{E(x)}</li>" for x in L(D["training"], lang))
    interests = "".join(f"<li>{E(L(x, lang))}</li>" for x in D["interests"])
    stats = "".join(f'<div><b>{s["value"]}{s["suffix"]}</b><span>{E(T["nomen"][i])}</span></div>' for i, s in enumerate(D["stats"]))
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>CV {E(D["name"])}</title><style>
@font-face{{font-family:B;src:url({fonts}/barlow-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:B;src:url({fonts}/barlow-latin-400-italic.woff2);font-weight:400;font-style:italic}}
@font-face{{font-family:B;src:url({fonts}/barlow-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:B;src:url({fonts}/barlow-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:C;src:url({fonts}/barlow-condensed-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:C;src:url({fonts}/barlow-condensed-latin-700-normal.woff2);font-weight:700}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
html,body{{margin:0}}
body{{font:400 9pt/1.36 B,sans-serif;color:#15212b}}
.page{{width:210mm;height:296.5mm;padding:10mm 11mm 10mm;display:flex;flex-direction:column;overflow:hidden}}
.frame{{border:.5mm solid #15212b;outline:.2mm solid #15212b;outline-offset:-1.6mm;flex:1;display:flex;flex-direction:column}}
header{{display:grid;grid-template-columns:28mm 1fr;gap:6mm;padding:5mm 7mm 4mm;border-bottom:.5mm solid #15212b}}
header img{{width:28mm;height:35mm;object-fit:cover;border:.3mm solid #15212b}}
h1{{font:700 27pt/0.95 C;margin:0 0 1.5mm;letter-spacing:-.2pt}}
.title{{font:600 13pt/1.1 C;margin:0 0 2.5mm;color:#c4161c}}
.summary{{margin:0;font-size:8.9pt;line-height:1.4}}
.contacts{{display:grid;grid-template-columns:repeat(4,auto);justify-content:space-between;padding:2.4mm 7mm;border-bottom:.3mm solid #15212b;font-size:8.6pt}}
.contacts i{{font:600 8.6pt C;font-style:normal;color:#4c5862;margin-right:1.2mm}}
.body{{display:grid;grid-template-columns:1fr 57mm;flex:1}}
.main{{padding:4.5mm 6mm 3mm 7mm}}
.side{{padding:4.5mm 6mm 3mm;border-left:.3mm solid #15212b;background:#eef1ee}}
h2{{font:700 12pt/1 C;margin:0 0 2.4mm;padding-bottom:1.2mm;border-bottom:.3mm solid #15212b;display:flex;justify-content:space-between}}
h2 span{{color:#c4161c;font-weight:600;font-size:9pt}}
section{{margin-bottom:3.4mm}}
.job{{margin-bottom:2.2mm}}
.jt{{display:flex;justify-content:space-between;gap:3mm;align-items:baseline}}
.jt h3,.edu b{{font:600 11pt/1.15 C;margin:0}}
.jt span,.edu > span{{font:600 9pt C;color:#4c5862;white-space:nowrap}}
.org{{margin:.2mm 0 .8mm;color:#4c5862;font-size:8.8pt}}
ul{{margin:0;padding-left:3.6mm}} li{{margin:.4mm 0}}
.edu{{display:grid;grid-template-columns:19mm 1fr;gap:2mm;margin-bottom:1.6mm}}
.side p{{margin:0 0 1.3mm}}
.side i{{font-style:normal;color:#4c5862;font-size:8.2pt;display:block}}
.side p{{font-size:8.8pt}} .side .ln{{display:flex;justify-content:space-between;margin-bottom:.8mm}} .side .ln i{{display:inline}}
.side section{{margin-bottom:3.4mm}} .side li{{font-size:8.8pt;margin:.25mm 0}}
.side ul{{padding-left:3.4mm}}
.stats{{display:grid;grid-template-columns:1fr 1fr;gap:2.2mm 3mm;margin-bottom:4mm}}
.stats b{{display:block;font:700 17pt/1 C;color:#15212b}}
.stats span{{font-size:7.8pt;color:#4c5862;line-height:1.2;display:block}}
footer{{border-top:.3mm solid #15212b;padding:2mm 7mm;display:flex;justify-content:space-between;font:600 9pt C}}
footer span:last-child{{color:#c4161c}}
</style></head><body><div class="page"><div class="frame">
<header><img src="{(ROOT / 'img' / 'hamza-cv.jpg').as_uri()}" alt="">
<div><h1>{E(D["name"])}</h1><p class="title">{E(", ".join([L(D["title"], lang)] + [r[0].lower() + r[1:] for r in L(D["roles"], lang)[1:3]]))}</p>
<p class="summary">{E(L(D["summary"], lang))}</p></div></header>
<div class="contacts"><span><i>Tél.</i>{E(D["phone"])}</span><span><i>{"E-mail" if lang == "fr" else "Email"}</i>{E(D["email"])}</span><span><i>Web</i>{E(D["site"])}</span><span><i>{"Adresse" if lang == "fr" else "Address"}</i>{E(L(D["location"], lang))}</span></div>
<div class="body"><div class="main">
<section><h2>{C["exp"]}<span>A-01</span></h2>{exp}</section>
<section><h2>{C["edu"]}<span>A-02</span></h2>{edu}</section>
<section><h2>{C["training"]}<span>A-03</span></h2><ul>{training}</ul></section>
</div><aside class="side">
<div class="stats">{stats}</div>
<section><h2>{C["expertise"]}</h2><ul>{expertise}</ul></section>
<section><h2>{C["soft"]}</h2>{soft}</section>
<section><h2>{C["langs"]}</h2>{langs}</section>
<section><h2>{C["interests"]}</h2><ul>{interests}</ul></section>
</aside></div>
<footer><span>{C["portfolio"]} : {E(D["site"])}</span><span>{"Références sur demande" if lang == "fr" else "References on request"}</span></footer>
</div></div></body></html>"""


def find_chrome():
    for c in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(c)
        if p:
            return p
    sys.exit("Chrome/Chromium not found: install it or run with --no-pdf")


def main():
    (ROOT / "index.html").write_text(page("fr"), encoding="utf-8")
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en" / "index.html").write_text(page("en"), encoding="utf-8")
    print("pages: index.html, en/index.html")
    if "--no-pdf" in sys.argv:
        return
    chrome = find_chrome()
    (ROOT / "cv").mkdir(exist_ok=True)
    for lang in ("fr", "en"):
        src = ROOT / "tools" / f"cv-{lang}.html"
        src.write_text(cv_html(lang), encoding="utf-8")
        out = ROOT / "cv" / f"Hamza-Mohamed-Mahamoud-CV-{lang.upper()}.pdf"
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={out}", src.as_uri()], check=True, capture_output=True)
        print("pdf:", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
