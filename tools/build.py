#!/usr/bin/env python3
"""Build the site content file and the CV PDFs from data/cv.json.

Usage:  python3 tools/build.py
Needs Google Chrome (or Chromium) for the PDF step.
"""
import json, html, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "cv.json").read_text(encoding="utf-8"))
E = html.escape

# 1) Site content
(ROOT / "assets").mkdir(exist_ok=True)
(ROOT / "assets" / "content.js").write_text(
    "/* Generated from data/cv.json by tools/build.py. Edit the JSON, not this file. */\nwindow.CV = "
    + json.dumps(DATA, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")

LABELS = {
    "fr": dict(profile="Profil", exp="Expérience professionnelle", edu="Formation", contact="Contact",
               langs="Langues", soft="Logiciels", training="Formation continue", interests="Centres d'intérêt",
               expertise="Domaines d'expertise", portfolio="Portfolio en ligne"),
    "en": dict(profile="Profile", exp="Professional experience", edu="Education", contact="Contact",
               langs="Languages", soft="Software", training="Further training", interests="Interests",
               expertise="Areas of expertise", portfolio="Online portfolio"),
}

ICON = {
    "phone": '<svg viewBox="0 0 24 24"><path d="M6 3h4l2 5-3 2a11 11 0 005 5l2-3 5 2v4a2 2 0 01-2 2A17 17 0 014 5a2 2 0 012-2z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24"><path d="M3 6h18v12H3z M3 7l9 6 9-6"/></svg>',
    "pin": '<svg viewBox="0 0 24 24"><path d="M12 21s-7-6.5-7-12a7 7 0 0114 0c0 5.5-7 12-7 12z M12 11.5a2.5 2.5 0 100-5 2.5 2.5 0 000 5z"/></svg>',
    "web": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18 M12 3a14 14 0 010 18 M12 3a14 14 0 000 18"/></svg>',
}


def cv_html(lang):
    L = lambda o: o[lang] if isinstance(o, dict) else o
    T = LABELS[lang]
    d = DATA
    fonts = (ROOT / "fonts").as_uri()

    exp = "".join(
        f'''<div class="job"><div class="job-top"><div><h3>{E(L(e["role"]))}</h3>
        <p class="org">{E(L(e["org"]))} · {E(e["place"])}</p></div>
        <span class="when">{E(L(e["start"]))} – {E(L(e["end"]))}</span></div>
        <ul>{"".join(f"<li>{E(p)}</li>" for p in L(e["points"]))}</ul></div>'''
        for e in d["experience"])
    edu = "".join(
        f'<div class="edu"><span class="when">{E(e["years"])}</span><div><h3>{E(L(e["title"]))}</h3><p class="org">{E(L(e["school"]))}</p></div></div>'
        for e in d["education"])
    expertise = "".join(f"<span>{E(L(s['title']))}</span>" for s in d["services"])
    langs = "".join(
        f'<li><span>{E(L(l["name"]))}</span><span class="lvl">{E(L(l["level"]))}</span><span class="bar"><i style="width:{l["dots"]*20}%"></i></span></li>'
        for l in d["languages"])
    soft = "".join(
        f'<div class="sg"><p>{E(L(g["group"]))}</p><div class="chips">{"".join(f"<span>{E(x)}</span>" for x in g["items"])}</div></div>'
        for g in d["software"])
    training = "".join(f"<li>{E(x)}</li>" for x in L(d["training"]))
    interests = "".join(f"<li>{E(L(x))}</li>" for x in d["interests"])

    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>CV · {E(d['name'])}</title>
<style>
@font-face{{font-family:Archivo;src:url({fonts}/archivo-latin-800-normal.woff2);font-weight:800}}
@font-face{{font-family:Archivo;src:url({fonts}/archivo-latin-900-normal.woff2);font-weight:900}}
@font-face{{font-family:Plex;src:url({fonts}/ibm-plex-sans-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Plex;src:url({fonts}/ibm-plex-sans-latin-400-italic.woff2);font-weight:400;font-style:italic}}
@font-face{{font-family:Plex;src:url({fonts}/ibm-plex-sans-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:Plex;src:url({fonts}/ibm-plex-sans-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:PlexMono;src:url({fonts}/ibm-plex-mono-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:PlexMono;src:url({fonts}/ibm-plex-mono-latin-500-normal.woff2);font-weight:500}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
html,body{{margin:0}}
body{{font:400 9.5pt/1.4 Plex,sans-serif;color:#13202f}}
.page{{width:210mm;height:297mm;display:grid;grid-template-columns:66mm 1fr;overflow:hidden}}
.side{{background:#13202f;color:#e9e5db;padding:11mm 6mm 8mm 8mm;position:relative}}
.side::after{{content:"";position:absolute;left:0;right:0;bottom:0;height:3mm;background:#d9480f}}
.badge{{width:17mm;height:17mm;border:1mm solid #f3f0e8;display:grid;place-items:center;font:900 17pt Archivo;color:#f3f0e8;position:relative;margin-bottom:6mm}}
.badge::after{{content:"";position:absolute;right:-2.6mm;bottom:-2.6mm;width:5mm;height:5mm;background:#d9480f}}
.photo{{width:40mm;height:53.3mm;border:.8mm solid #f3f0e8;position:relative;margin-bottom:5mm}}
.photo img{{display:block;width:100%;height:100%;object-fit:cover}}
.photo::after{{content:"";position:absolute;right:-2.8mm;bottom:-2.8mm;width:5.5mm;height:5.5mm;background:#d9480f}}
.side h2{{font:500 7.6pt PlexMono,monospace;letter-spacing:.12em;text-transform:uppercase;color:#f0a476;margin:5mm 0 2.2mm;padding-bottom:1.4mm;border-bottom:.25mm solid rgba(233,229,219,.25)}}
.side ul{{list-style:none;margin:0;padding:0}}
.contact li{{display:flex;gap:2.4mm;align-items:flex-start;margin:0 0 1.8mm;font-size:8.3pt;word-break:break-word}}
.contact svg{{width:3.6mm;height:3.6mm;flex-shrink:0;margin-top:.4mm;fill:none;stroke:#f0a476;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}}
.langs li{{display:grid;grid-template-columns:1fr auto;row-gap:1mm;margin-bottom:1.8mm;font-size:8.6pt}}
.langs .lvl{{font:400 7.6pt PlexMono,monospace;color:#b9c3cf}}
.langs .bar{{grid-column:1/-1;height:1.1mm;background:rgba(233,229,219,.18)}}
.langs .bar i{{display:block;height:100%;background:#f0a476}}
.sg{{margin-bottom:1.8mm}}
.sg p{{margin:0 0 1mm;font:400 7.4pt PlexMono,monospace;color:#b9c3cf;text-transform:uppercase;letter-spacing:.04em}}
.chips{{display:flex;flex-wrap:wrap;gap:1.2mm}}
.chips span{{font-size:8pt;border:.25mm solid rgba(233,229,219,.45);padding:.5mm 1.8mm;border-radius:1mm}}
.dash li{{position:relative;padding-left:3.4mm;margin-bottom:1.1mm;font-size:8.2pt;line-height:1.32}}
.dash li::before{{content:"";position:absolute;left:0;top:.62em;width:1.8mm;height:.3mm;background:#f0a476}}
.main{{padding:11mm 11mm 8mm 9mm;background:#fff;background-image:linear-gradient(rgba(31,79,143,.035) .2mm,transparent .2mm),linear-gradient(90deg,rgba(31,79,143,.035) .2mm,transparent .2mm);background-size:6mm 6mm}}
.name{{font:900 24pt/0.98 Archivo;letter-spacing:-.01em;text-transform:uppercase;margin:0}}
.title{{display:flex;align-items:center;gap:3mm;margin:3mm 0 0;font:500 11pt Plex;color:#1f4f8f}}
.title::after{{content:"";flex:1;height:.3mm;background:#13202f;opacity:.25}}
.motto{{font:italic 400 9.4pt Plex;color:#5d6773;margin:1.6mm 0 0}}
.main h2{{display:flex;align-items:center;gap:2.6mm;font:800 11pt Archivo;text-transform:uppercase;letter-spacing:.02em;margin:4.4mm 0 2.2mm}}
.main h2 b{{font:500 7.6pt PlexMono,monospace;border:.3mm solid #13202f;padding:.3mm 1.4mm;border-radius:.6mm}}
.main h2::after{{content:"";flex:1;height:.3mm;background:#13202f;opacity:.2}}
.summary{{margin:0;text-align:justify;hyphens:auto}}
.exp-tags{{display:flex;flex-wrap:wrap;gap:1.2mm;margin-top:2.2mm}}
.exp-tags span{{font:500 7.8pt PlexMono,monospace;background:#eef2f8;color:#1f4f8f;padding:.6mm 2mm;border-radius:1mm}}
.job{{padding:0 0 1.6mm 4mm;margin-bottom:1.8mm;border-left:.35mm solid #d6cfbf;position:relative;break-inside:avoid}}
.job::before{{content:"";position:absolute;left:-1.25mm;top:1.3mm;width:1.8mm;height:1.8mm;background:#d9480f;transform:rotate(45deg)}}
.job-top{{display:flex;justify-content:space-between;gap:3mm;align-items:baseline}}
.job h3,.edu h3{{font:600 10pt Plex;margin:0}}
.org{{margin:.3mm 0 0;color:#1f4f8f;font-weight:500;font-size:8.9pt}}
.when{{font:500 7.8pt PlexMono,monospace;color:#5d6773;white-space:nowrap;text-transform:uppercase}}
.job ul{{margin:.8mm 0 0;padding-left:3.6mm}}
.job li{{margin:.3mm 0;font-size:9.2pt}}
.job li::marker{{color:#d9480f}}
.edu{{display:grid;grid-template-columns:24mm 1fr;gap:3mm;margin-bottom:1.8mm}}
.foot{{margin-top:3mm;font:400 7.4pt PlexMono,monospace;color:#8a929c;display:flex;justify-content:space-between}}
</style></head><body><div class="page">
<aside class="side">
  <div class="photo"><img src="{(ROOT / 'img' / 'hamza-cv.jpg').as_uri()}" alt=""></div>
  <h2>{T['contact']}</h2>
  <ul class="contact">
    <li>{ICON['phone']}<span>{E(d['phone'])}</span></li>
    <li>{ICON['mail']}<span>{E(d['email'])}</span></li>
    <li>{ICON['pin']}<span>{E(L(d['location']))}</span></li>
    <li>{ICON['web']}<span>{E(d['site'])}</span></li>
  </ul>
  <h2>{T['langs']}</h2><ul class="langs">{langs}</ul>
  <h2>{T['soft']}</h2>{soft}
  <h2>{T['training']}</h2><ul class="dash">{training}</ul>
  <h2>{T['interests']}</h2><ul class="dash">{interests}</ul>
</aside>
<main class="main">
  <h1 class="name">{E(d['name'])}</h1>
  <p class="title">{E(L(d['title']))}</p>
  <p class="motto">{('« ' + E(L(d['motto']).rstrip('.')) + ' »') if lang == 'fr' else ('“' + E(L(d['motto'])) + '”')}</p>
  <h2><b>01</b>{T['profile']}</h2>
  <p class="summary">{E(L(d['summary']))}</p>
  <div class="exp-tags">{expertise}</div>
  <h2><b>02</b>{T['exp']}</h2>
  {exp}
  <h2><b>03</b>{T['edu']}</h2>
  {edu}
</main>
</div></body></html>"""


def find_chrome():
    for c in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(c)
        if p:
            return p
    sys.exit("Chrome/Chromium not found: install it to build the PDFs.")


chrome = find_chrome()
(ROOT / "cv").mkdir(exist_ok=True)
for lang, suffix in (("fr", "FR"), ("en", "EN")):
    src = ROOT / "tools" / f"cv-{lang}.html"
    src.write_text(cv_html(lang), encoding="utf-8")
    out = ROOT / "cv" / f"Hamza-Mohamed-Mahamoud-CV-{suffix}.pdf"
    subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out}", src.as_uri()], check=True, capture_output=True)
    print("wrote", out.relative_to(ROOT))
print("wrote assets/content.js")
