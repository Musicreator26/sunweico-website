# Sun Wei website (www.sunweico.com): Claude Code guide

Read this before any change. If the README disagrees on facts, the README wins; tell the user.

## What this is
- Static site: plain HTML, CSS, a little JS. No framework, no npm.
- 5 pages: index, dry-ice, sodam, about, contact. Plus 404.html, robots.txt, sitemap.xml, CNAME.
- Hosting: GitHub Pages from branch `main`, root folder. A push to main is live in about a minute.
- Domain and email: Turbify. DNS: www CNAME to musicreator26.github.io; root A 185.199.108.153; MX is Yahoo business mail.

## How to change the site
1. Edit `build.py` (all page text, prices and layout live there) or `assets/css/site.css` / `assets/js/site.js`.
2. Run `python build.py`. It rewrites every .html file. Do NOT edit .html files by hand: the next build overwrites them.
3. Preview: open index.html, or run `python -m http.server 8000` and open http://localhost:8000.
4. Check before pushing: every page on desktop and at 360 px phone width, no sideways scrolling, all images load, the quote form opens WhatsApp.
5. Show the user what changed. Commit and push only after the user says go.

## Hard rules
- Never touch DNS, Turbify, the CNAME file or GitHub Pages settings unless the user asks. Wrong DNS breaks the site or the company email.
- Never publish internal information: costs, margins, supplier names, the urgent same-day delivery rule, page 2 of any pricing PDF. The repo is public.
- Never name Royal Brunei Airlines or any customer. Use "local aviation operators".
- Never mention the dry ice manufacturer. No customer collection: delivery only.
- Do not promise a WhatsApp reply time.
- Brand: Sun Wei green #2F9A45, deep green #1F7A35, navy #0B1F33, orange #F06020 (small accents only). Poppins headings, Inter body. SodaM keeps its own logo.
- Writing: short sentences, simple English, no contractions, no em dashes.
- New photos: save into assets/img/, JPG about 1400 px on the long side. build.py adds width and height automatically.

## Key facts on the site (change in build.py if they change)
- WhatsApp / phone +673 722 6858, sales@sunweico.com
- Dry ice: slices 5 x 4 x 1 in, about 0.5 kg, BND 4.50; pellets 3 mm, BND 9 per kg; minimum 5 kg; order by 5 pm for next-day delivery; free in Bandar Seri Begawan area, Tutong / Temburong / KB-Seria BND 10
- SodaM: KT-160 BND 175; KT-201A and KT-202A BND 238; bundles +2 cylinders 210 / 273, +3 cylinders 245 / 308; refill 18; extra cylinder 35; water bottle 15; glass bottle 25; sold at Wisegeneration, Kiulap
