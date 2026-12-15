"""Builds the Sun Wei static website. Run: python3 build.py (writes the .html files next to it)."""
import os
from urllib.parse import quote

SITE = "https://www.sunweico.com"
WA = "https://wa.me/6737226858"
def wa(msg): return f"{WA}?text={quote(msg)}"
IG = "https://www.instagram.com/sodambrunei/"
FB = "https://www.facebook.com/BruneiSodaMaker"
IG_ICON = ('<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="2.5" width="19" height="19" rx="5.5" '
           'fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4.3" fill="none" stroke="currentColor" '
           'stroke-width="2"/><circle cx="17.4" cy="6.6" r="1.3" fill="currentColor"/></svg>')
FB_ICON = ('<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58'
           'c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 '
           '26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297'
           'h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12'
           'c0 5.628 3.874 10.35 9.101 11.647Z"/></svg>')
IG_LINK = f'<a class="social" href="{IG}" target="_blank" rel="noopener">{IG_ICON}@sodambrunei on Instagram</a>'
FB_LINK = f'<a class="social" href="{FB}" target="_blank" rel="noopener">{FB_ICON}Facebook</a>'

NAV = [("dry-ice.html", "Dry Ice"), ("sodam.html", "SodaM"), ("dry-ice.html#safety", "Safety"),
       ("about.html", "About"), ("contact.html", "Contact")]

WA_ICON = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-3.9-.5-5.6-1.5l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8.9 3.8.8a3.3 3.3 0 0 0 2.2-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.6-.4z"/></svg>')


def page(fname, title, desc, body, extra_head=""):
    cur = fname
    cur_attr = ' aria-current="page"'
    nav = "\n".join(
        f'<a href="{h}"{cur_attr if h == cur else ""}>{t}</a>' for h, t in NAV)
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/{'' if fname == 'index.html' else fname}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}/{'' if fname == 'index.html' else fname}">
<meta property="og:image" content="{SITE}/assets/img/og-image.jpg">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Poppins:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
{extra_head}</head>
<body>
<header class="site-header">
<div class="wrap">
<a class="logo" href="index.html" aria-label="Sun Wei home"><img src="assets/img/logo.svg" alt="Sun Wei, Dry Ice and SodaM" width="260" height="52"></a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav">Menu</button>
<nav class="nav" id="main-nav" aria-label="Main">
{nav}
<a class="btn btn-primary" href="{WA}">WhatsApp us</a>
</nav>
</div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
<div class="wrap">
<div class="stack"><img src="assets/img/logo-white.svg" alt="Sun Wei" width="220" height="44"><p>Dry ice for business. SodaM soda water makers for homes and cafés.</p></div>
<div class="stack"><b style="color:#fff">Office</b><p>3rd Floor, Unit 8, Telanai Point, Spg 590, Jalan Tutong, BF1920, Bandar Seri Begawan, Brunei Darussalam</p></div>
<div class="stack"><b style="color:#fff">Contact</b><p><a href="{WA}">WhatsApp +673 722 6858</a><br><a href="tel:+6737226858">Call +673 722 6858</a><br><a href="mailto:sales@sunweico.com">sales@sunweico.com</a><br><a href="{IG}" target="_blank" rel="noopener">SodaM on Instagram</a></p></div>
<p class="legal">© 2026 Sun Wei Trading Sdn Bhd (RC/00009627). SodaM is a Sun Wei product.</p>
</div>
</footer>
<a class="wa-float" href="{WA}" aria-label="Chat on WhatsApp">{WA_ICON}</a>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""
    html = add_img_sizes(html)
    with open(os.path.join(os.path.dirname(__file__) or ".", fname), "w", encoding="utf-8") as f:
        f.write(html)


def image_size(path):
    """Width and height of a PNG or JPEG, read from the file header. No extra libraries needed."""
    import struct
    with open(path, "rb") as f:
        data = f.read(64 * 1024)
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    raise ValueError("Cannot read image size: " + path)


def add_img_sizes(html):
    """Adds width and height to raster images that lack them, so pages do not jump while loading."""
    import re
    here = os.path.dirname(os.path.abspath(__file__))
    def fix(m):
        tag = m.group(0)
        if " width=" in tag or not re.search(r'src="(assets/img/[^"]+\.(?:jpg|png))"', tag):
            return tag
        src = re.search(r'src="([^"]+)"', tag).group(1)
        w, h = image_size(os.path.join(here, src))
        return tag[:-1] + f' width="{w}" height="{h}">'
    return re.sub(r"<img [^>]*>", fix, html)


SAFETY = """<div class="safety-grid">
<div><h3>Wear gloves</h3><p>Bare skin can be burned in seconds.</p></div>
<div><h3>Never seal it</h3><p>The gas needs to escape. A sealed box can burst.</p></div>
<div><h3>Keep air moving</h3><p>Store it in a ventilated room, not a closed cupboard.</p></div>
<div><h3>Boot, not cabin</h3><p>In a car, carry it in the boot or an open tray.</p></div>
</div>"""

LD = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"LocalBusiness","name":"Sun Wei","legalName":"Sun Wei Trading Sdn Bhd",
"url":"https://www.sunweico.com","logo":"https://www.sunweico.com/assets/img/logo.svg","telephone":"+6737226858","email":"sales@sunweico.com",
"address":{"@type":"PostalAddress","streetAddress":"3rd Floor, Unit 8, Telanai Point, Spg 590, Jalan Tutong","postalCode":"BF1920","addressLocality":"Bandar Seri Begawan","addressCountry":"BN"},
"description":"Dry ice supply and delivery in Brunei, and SodaM soda water makers.","foundingDate":"2014"}
</script>
"""

# ---------------- HOME ----------------
page("index.html", "Sun Wei | Dry Ice and SodaM, Brunei",
     "Fresh dry ice delivered across Brunei, from BND 4.50 a slice. SodaM soda water makers from BND 175. Order on WhatsApp.",
     f"""
<section class="section dark">
<div class="wrap stack" style="gap:24px">
<p class="eyebrow">Brunei's CO₂ specialist</p>
<h1 style="max-width:820px;font-size:clamp(40px,7vw,72px)">Fresh dry ice, on your schedule.</h1>
<p class="lead">Dry ice for business. SodaM soda water for homes and cafés. One local supplier, in business since 2014.</p>
<div class="grid" style="margin-top:16px">
<a class="door" href="dry-ice.html"><span class="eyebrow">For business</span><span class="title">Dry ice, made fresh</span><span class="muted">For exporters, processors, airlines, labs, hotels and events.</span><span class="go">Request a quote →</span></a>
<a class="door sodam" href="sodam.html"><span class="eyebrow" style="color:#3F6F2E">For home and cafés</span><span class="title">SodaM soda water maker</span><span class="muted">Fresh soda water with no electricity needed. Easy gas refills when you run out.</span><span class="go">See the models →</span></a>
</div>
</div>
</section>
<div class="strip"><div class="wrap">
<p>Trusted by local aviation operators</p><p>Free dry ice delivery in Bandar</p><p>Safety guidance with every order</p><p>Order by WhatsApp</p>
</div></div>
<section class="section">
<div class="wrap stack" style="gap:36px">
<div class="stack" style="max-width:680px"><h2>Two products. One gas.</h2><p class="lead">Everything we sell is built on CO₂. That is why we know how to store it, move it and handle it safely.</p></div>
<div class="grid">
<div class="card"><img class="photo" src="assets/img/dry-hero.jpg" alt="Fresh dry ice slices in an insulated box" loading="lazy"><h3>Dry Ice</h3><p class="muted">Solid CO₂ at minus 78.5°C. Keeps seafood, meat, samples and inflight meals frozen in transit.</p><p class="muted">Slices of 0.5 kg and 3 mm pellets. From 5 kg.</p><a href="dry-ice.html" style="font-weight:600;margin-top:auto">See dry ice →</a></div>
<div class="card" style="background:var(--sodam-tint);border-color:#DCEBD2"><img class="photo" src="assets/img/sodam-hero.jpg" alt="SodaM KT-160 soda water maker" loading="lazy"><img src="assets/img/sodam-logo.png" alt="SodaM" style="height:36px;width:auto;align-self:flex-start"><p class="muted">Make sparkling water at home or behind the counter. No electricity. No plastic bottles to buy.</p><p class="muted">From BND 175 with a filled CO₂ cylinder.</p><a href="sodam.html" style="font-weight:600;margin-top:auto;color:var(--sodam-grey)">See the models →</a></div>
</div>
</div>
</section>
<section class="section tint">
<div class="wrap stack" style="gap:32px">
<h2>Who we supply</h2>
<div class="grid">
<div class="card"><h3>Airlines and inflight catering</h3><p class="muted">Cold meals and carts, flight after flight.</p></div>
<div class="card"><h3>Seafood and frozen food exporters</h3><p class="muted">Product that lands as frozen as it left.</p></div>
<div class="card"><h3>Meat processing</h3><p class="muted">Fast chilling on the line and in transport.</p></div>
<div class="card"><h3>Laboratories and hospitals</h3><p class="muted">Frozen samples moved safely.</p></div>
<div class="card"><h3>Hotels, weddings and events</h3><p class="muted">Low fog effects for the big moment.</p></div>
<div class="card"><h3>Cafés and restaurants</h3><p class="muted">SodaM for fresh sparkling drinks.</p></div>
</div>
</div>
</section>
<section class="section">
<div class="wrap split" style="align-items:flex-start">
<div class="stack" style="gap:20px"><h2>Ordering is simple</h2>
<ol class="stack" style="padding-left:20px;margin:0;font-size:17px"><li>Tell us what you need on WhatsApp.</li><li>We confirm quantity, delivery day and price.</li><li>We deliver, with handling guidance on every order.</li></ol>
<p class="muted">Order dry ice by 5 pm for next-day delivery.</p></div>
<div class="card" style="background:var(--navy);color:#fff;border:0" id="safety-home"><h2 style="font-size:28px">Handle dry ice safely</h2><p style="color:#C9D6E3">Dry ice is minus 78.5°C and turns into CO₂ gas. Four rules keep everyone safe.</p>
<ul class="stack" style="gap:8px;padding-left:20px;margin:0"><li>Always wear insulated gloves.</li><li>Never seal it in an airtight container.</li><li>Store and carry it in a ventilated space.</li><li>In a car, keep it in the boot, never in the cabin.</li></ul>
<a href="dry-ice.html#safety" style="color:#9BD8A8;font-weight:600">Read the full safety guide</a></div>
</div>
</section>
<section class="section green">
<div class="wrap split">
<div class="stack"><h2>Need dry ice tomorrow?</h2><p style="color:#E3F2E7;font-size:18px">Message us on WhatsApp and we will confirm your order.</p></div>
<div class="btns" style="justify-content:flex-end"><a class="btn btn-light" href="{wa('Hello Sun Wei, I would like to order dry ice.')}">WhatsApp +673 722 6858</a><a class="btn btn-outline" href="dry-ice.html#quote">Request a quote</a></div>
</div>
</section>
""", LD)

# ---------------- DRY ICE ----------------
page("dry-ice.html", "Dry Ice Brunei | Slices and Pellets Delivered | Sun Wei",
     "Fresh dry ice slices (BND 4.50 each) and pellets (BND 9 per kg) delivered across Brunei. Order by 5 pm for next-day delivery. Free in Bandar.",
     f"""
<section class="section dark">
<div class="wrap split">
<div class="stack" style="gap:22px"><p class="eyebrow">Sun Wei Dry Ice</p><h1>Fresh dry ice, on your schedule.</h1>
<p class="lead">For exporters, processors, airlines, labs and events across Brunei. Trusted by local aviation operators.</p>
<div class="btns"><a class="btn btn-light" href="#quote">Request a quote</a><a class="btn btn-outline" href="{wa('Hello Sun Wei, I would like to order dry ice.')}">WhatsApp +673 722 6858</a></div></div>
<div style="max-width:460px"><img src="assets/img/dry-hero.jpg" alt="A fresh dry ice slice going into an insulated box" width="1400" height="1197" style="border-radius:16px;aspect-ratio:4/3.4;object-fit:cover"></div>
</div>
</section>
<section class="section">
<div class="wrap stack" style="gap:32px"><h2>Choose the right form</h2>
<div class="grid">
<div class="card"><img class="photo" src="assets/img/dry-slice.jpg" alt="A dry ice slice coming off the press" loading="lazy"><h3>Slices</h3><p class="muted">Flat and easy to stack in cartons, cool boxes and inflight carts. Lasts longer than pellets.</p><p><b>5 × 4 × 1 inch · about 0.5 kg · BND 4.50 each</b></p></div>
<div class="card"><figure style="margin:0"><img class="photo" src="assets/img/dry-pellets.jpg" alt="Dry ice pellets" loading="lazy"><figcaption>Photo for illustration only.</figcaption></figure><h3>Pellets</h3><p class="muted">Fill gaps fast. Suits sample boxes, processing lines and events.</p><p><b>3 mm · BND 9 per kg</b></p></div>
<div class="card soft"><h3>Minimum order</h3><p class="muted">5 kg per order. That is 10 slices.</p><p><b>Tell us your journey time and we will size the order.</b></p></div>
</div></div>
</section>
<section class="section tint">
<div class="wrap stack" style="gap:32px"><h2>How our customers use it</h2>
<div class="grid">
<div class="card"><h3>Seafood and frozen food exporters</h3><p class="muted">Keep the catch frozen from packing to arrival.</p></div>
<div class="card"><h3>Meat processing</h3><p class="muted">Chill product quickly on the line and in transport.</p></div>
<div class="card"><h3>Airlines and inflight catering</h3><p class="muted">Keep meals and carts cold on every flight.</p></div>
<div class="card"><h3>Laboratories and hospitals</h3><p class="muted">Move frozen samples between sites safely.</p></div>
<div class="card"><h3>Hotels, weddings and events</h3><p class="muted">Low-lying fog for entrances and first dances.</p></div>
<div class="card"><h3>Freezer backup</h3><p class="muted">Save freezer stock during a power cut.</p></div>
</div></div>
</section>
<section class="section">
<div class="wrap stack" style="gap:32px"><div class="stack"><h2>Ways to buy</h2><p class="muted">All orders are invoiced by Sun Wei Trading Sdn Bhd.</p></div>
<div class="grid">
<div class="card" style="border:2px solid var(--green-deep)"><h3>Contract supply</h3><p class="muted">Regular deliveries on a fixed schedule and rate.</p><p class="price" style="font-size:18px">Ask for our contract rate</p></div>
<div class="card"><h3>Business orders</h3><p class="muted">Order when you need it. Minimum 5 kg (10 slices).</p><p class="price" style="font-size:18px">BND 4.50 per slice</p></div>
<div class="card"><h3>Event pack</h3><p class="muted">A ready pack for one event, with handling guidance.</p><p class="price" style="font-size:18px">Ask for our rate</p></div>
</div></div>
</section>
<section class="section tint" id="delivery">
<div class="wrap stack" style="gap:24px"><h2>Ordering and delivery</h2>
<div class="split" style="align-items:flex-start">
<div class="table-wrap" style="flex:2 1 520px"><table class="t t-stack">
<thead><tr><th scope="col" style="width:30%">Order type</th><th scope="col">How it works</th></tr></thead>
<tbody>
<tr><th scope="row">Standard</th><td data-label="">Order by 5 pm the day before. Delivered the next day, to all four districts.</td></tr>
<tr><th scope="row">Need it sooner?</th><td data-label="">WhatsApp us and we will do our best.</td></tr>
<tr><th scope="row">Delivery charge</th><td data-label="">Free in the Bandar Seri Begawan area. Tutong, Temburong and Kuala Belait / Seria: BND 10.</td></tr>
</tbody></table></div>
<figure style="margin:0;flex:1 1 260px"><img src="assets/img/dry-pack.jpg" alt="Dry ice packed in an insulated box" loading="lazy" style="border-radius:12px;height:260px;width:100%;object-fit:cover"><figcaption>Packed in insulated boxes for the journey.</figcaption></figure>
</div></div>
</section>
<section class="section dark" id="safety">
<div class="wrap split" style="align-items:flex-start">
<div class="stack"><h2>Safety first</h2><p class="lead">Dry ice is minus 78.5°C. As it warms, it turns straight into CO₂ gas. Handled right, it is safe. Every order comes with this guidance.</p></div>
{SAFETY}
</div>
</section>
<section class="section" id="quote">
<div class="wrap split" style="align-items:flex-start">
<div class="stack" style="gap:20px"><h2>Request a quote</h2><p class="muted">Tell us what you need and we will confirm your order on WhatsApp.</p>
<h3 style="margin-top:12px">Common questions</h3>
<div class="stack" style="gap:4px"><b>How long does dry ice last?</b><p class="muted">It depends on the box and the form. Tell us your journey time and we will size the order.</p></div>
<div class="stack" style="gap:4px"><b>Where do you deliver?</b><p class="muted">Free delivery within the Bandar Seri Begawan area. Tutong, Temburong and Kuala Belait / Seria: BND 10 per delivery.</p></div>
</div>
<form class="form" id="quote-form">
<label>Name<input name="name" type="text" autocomplete="name" required></label>
<label>Company<input name="company" type="text" autocomplete="organization"></label>
<label>Industry<select name="industry"><option>Seafood or frozen food</option><option>Meat processing</option><option>Airline or catering</option><option>Lab or hospital</option><option>Hotel or events</option><option>Other</option></select></label>
<div class="row"><label>Quantity (kg)<input name="qty" type="number" min="5" step="0.5" required></label><label>Needed by<input name="date" type="date"></label></div>
<label>Delivery area<select name="area"><option>Bandar Seri Begawan area</option><option>Tutong</option><option>Temburong</option><option>Kuala Belait / Seria</option></select></label>
<button class="btn btn-primary" type="submit">Send on WhatsApp</button>
<p class="muted" style="font-size:13px">This opens WhatsApp with your request filled in.</p>
</form>
</div>
</section>
""")

# ---------------- SODAM ----------------
def model(img, alt, name, desc, price):
    return f'<div class="card"><div class="product"><img src="assets/img/{img}" alt="{alt}" loading="lazy"></div><h3>{name}</h3><p class="muted">{desc}</p><p class="price">{price}</p><a class="btn btn-primary" href="{wa(f"Hello Sun Wei, I would like the SodaM {name}.")}">Order {name}</a></div>'

page("sodam.html", "SodaM Soda Water Maker Brunei | From BND 175 | Sun Wei",
     "SodaM soda water makers: KT-160 from BND 175, KT-201A and KT-202A BND 238. No electricity needed. CO₂ refills BND 18. Also at Wisegeneration, Kiulap.",
     f"""
<section class="section" style="background:var(--sodam-tint)">
<div class="wrap split">
<div class="stack" style="gap:22px"><img src="assets/img/sodam-logo.png" alt="SodaM" style="height:60px;width:auto;align-self:flex-start">
<h1>Fresh sparkling water at home. No electricity.</h1>
<p class="lead" style="color:var(--sodam-grey)">Press the button and plain water turns sparkling in seconds. Mix in calamansi, lime or your own syrup. No plastic bottles to carry home.</p>
<div class="btns"><a class="btn btn-primary" href="#models">See the models</a><a class="btn btn-outline" style="color:var(--green-deep)" href="{wa('Hello Sun Wei, I am interested in SodaM.')}">WhatsApp +673 722 6858</a></div>
<p class="muted" style="font-size:14px">A Sun Wei product · Follow {IG_LINK} and {FB_LINK}</p></div>
<div style="max-width:460px"><img src="assets/img/sodam-hero.jpg" alt="SodaM KT-160 soda water maker on a marble table" width="1200" height="1600" style="border-radius:18px;aspect-ratio:3/4;object-fit:cover"></div>
</div>
</section>
<section class="section" id="models">
<div class="wrap stack" style="gap:32px"><div class="stack"><h2>Choose your SodaM</h2><p class="muted">Every starter kit includes the machine and one filled CO₂ cylinder.</p></div>
<div class="grid">
{model('sodam-kt160.jpg','SodaM KT-160 in matt black','KT-160','Matt black. Compact for any kitchen counter.','BND 175')}
{model('sodam-kt201a.png','SodaM KT-201A in stainless steel','KT-201A','Stainless steel. Bottle fully enclosed. 1 L glass bottle.','BND 238')}
{model('sodam-kt202a.jpg','SodaM KT-202A in stainless steel','KT-202A','Stainless steel. 1 L glass bottle.','BND 238')}
</div></div>
</section>
<section class="section tint">
<div class="wrap stack" style="gap:24px"><div class="stack"><h2>Bundles</h2><p class="muted">Extra filled cylinders mean fewer trips for refills.</p></div>
<div class="table-wrap"><table class="t t-stack">
<thead><tr><th scope="col" style="width:40%">Package</th><th scope="col" class="num">KT-160</th><th scope="col" class="num">KT-201A</th><th scope="col" class="num">KT-202A</th></tr></thead>
<tbody>
<tr><th scope="row">Starter kit: machine + 1 filled cylinder</th><td class="num" data-label="KT-160">BND 175</td><td class="num" data-label="KT-201A">BND 238</td><td class="num" data-label="KT-202A">BND 238</td></tr>
<tr><th scope="row">Bundle: machine + 2 filled cylinders</th><td class="num" data-label="KT-160">BND 210</td><td class="num" data-label="KT-201A">BND 273</td><td class="num" data-label="KT-202A">BND 273</td></tr>
<tr><th scope="row">Bundle: machine + 3 filled cylinders</th><td class="num" data-label="KT-160">BND 245</td><td class="num" data-label="KT-201A">BND 308</td><td class="num" data-label="KT-202A">BND 308</td></tr>
</tbody></table></div></div>
</section>
<section class="section">
<div class="wrap split" style="align-items:flex-start">
<div class="stack" style="gap:8px"><h2 style="margin-bottom:12px">Refills and extras</h2>
<div class="price-list">
<div><span><b>CO₂ refill</b><br><span class="muted" style="font-size:14px">Swap your empty cylinder for a full one</span></span><b>BND 18</b></div>
<div><b>Extra filled CO₂ cylinder</b><b>BND 35</b></div>
<div><b>Water bottle</b><b>BND 15</b></div>
<div><b>Glass bottle</b><b>BND 25</b></div>
</div>
<a class="btn btn-primary" style="margin-top:16px;align-self:flex-start" href="{wa('Hello Sun Wei, I would like a SodaM gas refill.')}">Book a refill on WhatsApp</a></div>
<div class="card" style="background:var(--sodam-tint);border:0;flex-direction:row;align-items:center;gap:20px;max-width:420px"><img src="assets/img/sodam-cylinder.jpg" alt="SodaM CO₂ cylinder" loading="lazy" style="width:130px;height:200px;object-fit:cover;border-radius:10px"><p class="muted">One cylinder makes up to 60 litres of sparkling water. Bring it back empty and pay only for the gas.</p></div>
</div>
</section>
<section class="section green">
<div class="wrap split"><div class="stack"><h2>Order or refill on WhatsApp</h2><p style="color:#E3F2E7;font-size:18px">Tell us the model or refill you need. All models are also available at Wisegeneration, Kiulap.</p></div>
<div class="btns" style="justify-content:flex-end"><a class="btn btn-light" href="{wa('Hello Sun Wei, I am interested in SodaM.')}">WhatsApp +673 722 6858</a><a class="btn btn-outline" href="{IG}" target="_blank" rel="noopener">{IG_ICON}See SodaM on Instagram</a><a class="btn btn-outline" href="{FB}" target="_blank" rel="noopener">{FB_ICON}SodaM on Facebook</a></div></div>
</section>
""")

# ---------------- ABOUT ----------------
page("about.html", "About Sun Wei | Brunei Dry Ice and SodaM Supplier since 2014",
     "Sun Wei Trading Sdn Bhd is a Brunei company, since 2014. We supply dry ice to business and SodaM soda water makers to homes and cafés.",
     f"""
<section class="section dark"><div class="wrap stack" style="gap:22px"><p class="eyebrow">About Sun Wei</p><h1>A Brunei company, since 2014.</h1>
<p class="lead">We focus on two things we know well: dry ice for business, and SodaM soda water makers for homes and cafés. Both run on CO₂, so we know how to store it, move it and handle it safely.</p></div></section>
<section class="section"><div class="wrap stack" style="gap:32px"><h2>What we stand for</h2><div class="grid">
<div class="pillar stack" style="gap:8px"><h3>Fresh</h3><p class="muted">Dry ice packed in insulated boxes, so it arrives in good condition.</p></div>
<div class="pillar stack" style="gap:8px"><h3>Reliable</h3><p class="muted">Order by 5 pm and it is with you the next day, across all four districts.</p></div>
<div class="pillar stack" style="gap:8px"><h3>Safe</h3><p class="muted">Handling guidance with every dry ice order.</p></div>
<div class="pillar stack" style="gap:8px"><h3>Local</h3><p class="muted">Based in Bandar Seri Begawan. One WhatsApp message away.</p></div>
</div></div></section>
<section class="section tint"><div class="wrap split" style="align-items:flex-start">
<div class="stack" style="gap:20px"><h2>Who we serve</h2><p class="lead">Trusted by local aviation operators. We also supply seafood and frozen food exporters, meat processors, laboratories, hospitals, hotels and event planners. SodaM serves homes and cafés across Brunei.</p>
<div class="btns"><a class="btn btn-primary" href="dry-ice.html">Dry ice for business</a><a class="btn btn-outline" style="color:var(--green-deep)" href="sodam.html">SodaM for home</a></div></div>
<div class="table-wrap"><table class="t" style="min-width:0"><tbody>
<tr><th scope="row" style="width:38%">Company</th><td>Sun Wei Trading Sdn Bhd</td></tr>
<tr><th scope="row">Registration</th><td>RC/00009627</td></tr>
<tr><th scope="row">Established</th><td>2014</td></tr>
<tr><th scope="row">Office</th><td>3rd Floor, Unit 8, Telanai Point, Spg 590, Jalan Tutong, BF1920, Bandar Seri Begawan</td></tr>
<tr><th scope="row">Brands</th><td>Sun Wei Dry Ice · SodaM</td></tr>
</tbody></table></div>
</div></section>
<section class="section green"><div class="wrap split"><h2>Ready to order?</h2><div class="btns" style="justify-content:flex-end"><a class="btn btn-light" href="{WA}">WhatsApp +673 722 6858</a></div></div></section>
""")

# ---------------- CONTACT ----------------
page("contact.html", "Contact Sun Wei | WhatsApp +673 722 6858",
     "Order dry ice or SodaM on WhatsApp +673 722 6858, or email sales@sunweico.com. Office at Telanai Point, Jalan Tutong, Bandar Seri Begawan.",
     f"""
<section class="section dark"><div class="wrap stack" style="gap:18px"><h1>Talk to us.</h1><p class="lead">WhatsApp is the fastest way to order dry ice, a SodaM or a gas refill.</p></div></section>
<section class="section"><div class="wrap grid">
<div class="card" style="background:var(--green-deep);color:#fff;border:0"><p class="eyebrow" style="color:#CDEBD5">WhatsApp or call</p><h2 style="font-size:30px">+673 722 6858</h2><p style="color:#E3F2E7">Tell us what you need and where. We will confirm your order.</p><div class="btns" style="margin-top:auto"><a class="btn btn-light" href="{WA}">Open WhatsApp</a><a class="btn btn-outline" href="tel:+6737226858">Call</a></div></div>
<div class="card"><p class="eyebrow">Email</p><h2 style="font-size:24px"><a href="mailto:sales@sunweico.com" style="color:inherit">sales@sunweico.com</a></h2><p class="muted">For quotations, contract supply and invoices.</p></div>
<div class="card"><p class="eyebrow">Office</p><p style="font-size:17px">3rd Floor, Unit 8, Telanai Point, Spg 590, Jalan Tutong, BF1920, Bandar Seri Begawan</p><p class="muted" style="font-size:14px">Sun Wei Trading Sdn Bhd (RC/00009627)</p></div>
</div></section>
<section class="section tint"><div class="wrap grid">
<div class="stack"><h2 style="font-size:30px">Dry ice delivery</h2><p class="muted">Order by 5 pm the day before. Delivered the next day, to all four districts.</p><p class="muted">Free in the Bandar Seri Begawan area. Tutong, Temburong and Kuala Belait / Seria: BND 10.</p><a href="dry-ice.html" style="font-weight:600">Dry ice details →</a></div>
<div class="stack"><h2 style="font-size:30px">See SodaM in store</h2><p class="muted">All three SodaM models are on sale at Wisegeneration, Kiulap. Gas refills by WhatsApp.</p><a href="sodam.html" style="font-weight:600">SodaM models and prices →</a><a href="{IG}" target="_blank" rel="noopener" style="font-weight:600">SodaM on Instagram: @sodambrunei →</a></div>
</div></section>
""")

# robots, sitemap, 404
base = os.path.dirname(__file__) or "."
open(os.path.join(base, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = ["", "dry-ice.html", "sodam.html", "about.html", "contact.html"]
open(os.path.join(base, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
page("404.html", "Page not found | Sun Wei", "Page not found.",
     f'<section class="section"><div class="wrap stack" style="gap:18px"><h1>Page not found.</h1><p class="lead">The page you wanted is not here. Try the home page, or message us on WhatsApp.</p><div class="btns"><a class="btn btn-primary" href="index.html">Home</a><a class="btn btn-outline" style="color:var(--green-deep)" href="{WA}">WhatsApp us</a></div></div></section>')
print("built")
