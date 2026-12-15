# Sun Wei website (www.sunweico.com)

Static website, 5 pages, no database, no monthly software. Built 16 Dec 2026.

## Pages
- index.html: Home
- dry-ice.html: Dry Ice (sizes, prices, delivery, safety, quote form that opens WhatsApp)
- sodam.html: SodaM (models, bundles, refills)
- about.html, contact.html
- 404.html, robots.txt, sitemap.xml

## How to preview on your PC
Double-click index.html. It opens in your browser. Fonts load from Google when online.

## How to change text or prices
Ask Claude (in the Sun Wei project or Claude Code) to edit build.py, then run:
    python build.py
build.py writes all the .html files. Editing an .html file by hand also works, but build.py will overwrite it next time.

## Images
assets/img holds every image. Keep the same file name when you replace a photo.

## Going live (Option B: website only, domain and email stay at Turbify)
1. Upload this whole folder to a static host (for example Cloudflare Pages or Netlify). Check current plans and prices first.
2. Test the temporary address the host gives you, on a phone and a laptop.
3. Before touching anything at Turbify, screenshot every DNS record (especially MX and TXT, which run your email).
4. At Turbify DNS, change only the website records (the root "A" record and the "www" record) to the values the host gives you. Do not change MX or TXT records.
5. Test the site and send and receive one email at sales@sunweico.com.
6. Do not cancel the Turbify plan until the new site has run for about 30 days.

## Facts used on the site (change here if they change)
- WhatsApp / phone: +673 722 6858. Email: sales@sunweico.com
- Dry ice: slices 5 x 4 x 1 in, about 0.5 kg, BND 4.50 each; pellets 3 mm, BND 9 per kg; minimum 5 kg
- Delivery: order by 5 pm the day before; free in Bandar Seri Begawan area; Tutong, Temburong, KB / Seria BND 10
- SodaM: KT-160 BND 175; KT-201A and KT-202A BND 238; bundles +2 cylinders BND 210 / 273, +3 BND 245 / 308; refill BND 18; extra filled cylinder BND 35; water bottle BND 15; glass bottle BND 25; 60 litres per cylinder; on sale at Wisegeneration, Kiulap
