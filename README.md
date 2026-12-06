# Hamza Mohamed Mahamoud · Civil Engineer Portfolio

Bilingual (French / English) portfolio and CV of Hamza Mohamed Mahamoud, civil engineer in Djibouti.

Live: https://ingenieurhamza.vercel.app (French) · https://ingenieurhamza.vercel.app/en/ (English)

## What's inside
- `data/cv.json`: **single source of truth** for every fact on the site and in the CVs, in both languages
- `tools/build.py`: generates `index.html` (FR), `en/index.html` (EN) and both CV PDFs from `data/cv.json`
- `styles.css`, `script.js`: static site, no framework (the script only handles the mobile menu and old `?lang=` links)
- `cv/Hamza-Mohamed-Mahamoud-CV-FR.pdf`, `cv/Hamza-Mohamed-Mahamoud-CV-EN.pdf`: A4, one page (these paths are used by the job-applicant agent, keep them)
- `fonts/`: self-hosted Barlow and Barlow Condensed
- `img/`: portrait, CV photo, social preview

## Design
The site is a drawing set: each section is a numbered sheet (A-01 … A-05), the hero is a villa floor plan
generated from the same plan data as the Villas section, with a title block, and the only accent colour is the red
used for dimensions and mark-ups. The floor plans are drawn as SVG at build time.

## Update the content
1. Edit `data/cv.json`.
2. Run `python3 tools/build.py` (needs Google Chrome or Chromium for the PDFs; `--no-pdf` skips them).
3. Commit and push: Vercel redeploys automatically.

Contact: hamzamohamedmoud@gmail.com · +253 77 23 07 24
