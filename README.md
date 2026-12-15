# Sun Wei website (www.sunweico.com)

Static website, 5 pages, no database, no monthly software. Built 16 Dec 2026.

## Pages
- index.html: Home
- dry-ice.html: Dry Ice (sizes, prices, delivery, safety, quote form that opens WhatsApp)
- sodam.html: SodaM (models, bundles, refills)
- about.html, contact.html
- 404.html, robots.txt, sitemap.xml

## How to preview on your PC
Double-click index.html. It opens in your browser. Or see the test address below. Fonts load from Google when online.

## How to change text or prices
Open this folder in Claude Code. It reads CLAUDE.md automatically. Ask for the change; it edits build.py, runs
    python build.py
checks the pages, then pushes when you say go. build.py needs only Python 3 (no extra packages) and rewrites every .html file, so never edit .html files by hand.

## Images
assets/img holds every image. Keep the same file name when you replace a photo.

## Where it lives
- Code: https://github.com/Musicreator26/sunweico-website (branch main)
- Live: https://www.sunweico.com (launched 16 Dec 2026). The old github.io test address now forwards here.
- Hosting: GitHub Pages, from main, root folder. Every push to main updates the site in about a minute.

## How www.sunweico.com is connected (done 16 Dec 2026; domain and email stay at Turbify)
1. At Turbify, screenshot every DNS record first, especially MX and TXT (they run email).
2. GitHub repo Settings > Pages > Custom domain: enter www.sunweico.com and Save. Do this just before step 3, not earlier: once saved, the test address redirects to sunweico.com.
3. At Turbify DNS:
   - www: CNAME to musicreator26.github.io (remove any old A record for www)
   - root (@): A record 185.199.108.153 (Turbify allows only one root A record, so the other three GitHub IPs 185.199.109/110/111.153 could not be added; one works)
   - Do NOT touch MX, TXT or mail records.
4. Wait (minutes, up to 24 hours). When GitHub Pages shows the DNS check passed, tick Enforce HTTPS.
5. Test www.sunweico.com and sunweico.com on phone and laptop. Send and receive one email at sales@sunweico.com.
6. Keep the Turbify plan about 30 days before changing it.
(GitHub DNS values checked 16 Dec 2026 against docs.github.com.)

## Facts used on the site (change here if they change)
- WhatsApp / phone: +673 722 6858. Email: sales@sunweico.com
- Dry ice: slices 5 x 4 x 1 in, about 0.5 kg, BND 4.50 each; pellets 3 mm, BND 9 per kg; minimum 5 kg
- Delivery: order by 5 pm the day before; free in Bandar Seri Begawan area; Tutong, Temburong, KB / Seria BND 10
- SodaM: KT-160 BND 175; KT-201A and KT-202A BND 238; bundles +2 cylinders BND 210 / 273, +3 BND 245 / 308; refill BND 18; extra filled cylinder BND 35; water bottle BND 15; glass bottle BND 25; 60 litres per cylinder; on sale at Wisegeneration, Kiulap
