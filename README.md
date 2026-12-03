# Hamza Mohamed Mahamoud · Civil Engineer Portfolio

Bilingual (French / English) portfolio and CV of Hamza Mohamed Mahamoud, civil engineer in Djibouti.

Live: https://hamza-genie-civil.vercel.app

## What's inside
- `index.html`, `styles.css`, `script.js`: static site, no framework, no build step needed to serve it
- `data/cv.json`: **single source of truth** for all CV content, in both languages
- `assets/content.js`: generated from `data/cv.json` (do not edit by hand)
- `cv/`: the CV as PDF, in French and English (A4, one page)
- `fonts/`: self-hosted Archivo and IBM Plex fonts
- `tools/build.py`: rebuilds `assets/content.js` and both PDFs

## Features
- FR / EN switch (remembered, and shareable with `?lang=fr` or `?lang=en`)
- Animated blueprint drawing, typed roles, counters, scroll reveals
- Filterable projects with detail windows
- Timeline, skills, languages, contact form that opens the visitor's email app
- Responsive, keyboard accessible, respects reduced-motion settings

## Update the content
1. Edit `data/cv.json`.
2. Run `python3 tools/build.py` (needs Google Chrome or Chromium for the PDFs).
3. Commit and push: Vercel redeploys automatically.

Contact: hamzamohamedmoud@gmail.com · +253 77 23 07 24
