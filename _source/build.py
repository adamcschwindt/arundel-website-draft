#!/usr/bin/env python3
"""Builds the Arundel draft site pages from one place.

Run:  python3 "_source/build.py"   (from the 'Arundel Website Draft' folder)
It rewrites the .html pages in the folder. Header, footer and hours live here once.
"""
from pathlib import Path
import time
import hashlib as _hl
VER = _hl.md5(b''.join((Path(__file__).resolve().parent.parent / 'assets' / n).read_bytes() for n in ('style.css', 'site.js'))).hexdigest()[:10]  # cache-buster: changes only when the styles change

OUT = Path(__file__).resolve().parent.parent

PHONE = "814-725-1079"
PHONE_LINK = "tel:+18147251079"
EMAIL = "info@arundelcellars.com"
ADDRESS = "11727 East Main Rd, North East, PA 16428"
SHOP = "https://vinoshipper.com/shop/arundel_cellars_brewing_co"
GIFT = "https://www.toasttab.com/arundel-cellars-brewing-co-11727-east-main-rd/giftcards"
NEWS = "https://www.toasttab.com/arundel-cellars-brewing-co-11727-east-main-rd/marketing-signup"
FB = "https://www.facebook.com/@ArundelCellarsBrewing/"
IG = "https://www.instagram.com/arundelcellarsbrewing/"
MAP_EMBED = "https://www.google.com/maps?q=Arundel+Cellars+%26+Brewing+Co,+11727+E+Main+Rd,+North+East,+PA+16428&output=embed"
MAP_LINK = "https://www.google.com/maps/dir/?api=1&destination=11727+E+Main+Rd,+North+East,+PA+16428"
RETAIL_MAP = "https://www.google.com/maps/d/embed?mid=19cXMk7wOWzvuuWMHft8YhgZCR14LlaA&ehbc=2E312F"

HOURS = [
    ("Monday", "11am – 6pm"), ("Tuesday", "11am – 6pm"), ("Wednesday", "11am – 8pm"),
    ("Thursday", "11am – 6pm"), ("Friday", "11am – 9pm"), ("Saturday", "11am – 9pm"),
    ("Sunday", "12pm – 5pm"),
]

def U(pid, w=1600):
    """Unsplash hotlink (free Unsplash License). See credits.html."""
    return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=70"

IMG = {
    "vineyard": "1506377247377-2a5b3b417ebb",
    "redwine": "1474722883778-792e7990302f",
    "bottles": "1516594915697-87eb3b1c14ea",
    "toast": "1510812431401-41d2bd2722f3",
    "tanks": "1528823872057-9c018a7a7553",
    "beerpour": "1535958636474-b021ee887b13",
    "mug": "1608270586620-248524c67de9",
    "flatbread": "1513104890138-7c749659a591",
    "plates": "1504674900247-0877df9cc836",
    "music": "1501612780327-45045538702b",
    "bar": "1543007630-9710e4a00a20",
    "rose": "1558001373-7b93ee48ffa0",
    "dog": "1567529684892-09290a1b2d05",
}

STOCK = '<span class="photo-tag">Stock photo – swap for Arundel photo</span>'

WINES = ["Blackbird", "Blossom", "Blue Trolley", "Chardonnay", "Cottage Blend", "Handsome Cab", "Noiret", "Offbeat",
         "Reunion", "Riesling", "Sparks", "Sunset Rosé", "Timekeeper", "Traminette", "Vignoles", "Wild Child"]  # gallery on Drinks page
def _slug(n):
    return n.lower().replace(" ", "-").replace("é", "e")
BOTTLES = "".join(
    f'<figure><img src="img/wines/{_slug(n)}.jpg" alt="{n} bottle" loading="lazy"><figcaption>{n}</figcaption></figure>'
    for n in WINES)

def ph(text):
    return f'<span class="ph">[PLACEHOLDER: {text}]</span>'

NAV = [
    ("wine.html", "Wine"), ("beer-cider.html", "Beer &amp; Cider"), ("menu.html", "Food"),
    ("events.html", "Events &amp; Music"), ("mug-club.html", "Mug Club"),
    ("private-events.html", "Private Events"), ("visit.html", "Visit"),
]  # wine-club.html is built but on hold: not linked until the board approves a wine club

def hours_table():
    rows = "".join(f"<tr><td>{d}</td><td>{h}</td></tr>" for d, h in HOURS)
    return f'<table class="hours">{rows}</table>'

TODAY_STAMP = time.strftime("%B %-d, %Y")

def page(fname, title, desc, body):
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == fname else ""}>{label}</a>'
        for href, label in NAV
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<script>document.documentElement.className+=" js"</script>
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="img/favicon-32.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<meta name="theme-color" content="#6e1f2f">
<link rel="stylesheet" href="assets/style.css?v={VER}">
</head>
<body{" class=\"has-hero\"" if "class=\"hero2" in body else ""}>
<div class="draft-bar">DRAFT for board review – not the live website. Yellow boxes = items to check. Gray boxes = photos still to come.</div>

<div class="age-gate" id="age-gate" hidden role="dialog" aria-modal="true" aria-labelledby="age-title">
  <div class="age-box">
    <p class="eyebrow">Arundel Cellars &amp; Brewing Co.</p>
    <h2 id="age-title">Are you 21 or older?</h2>
    <p>You must be of legal drinking age to visit this site.</p>
    <div class="btn-row"><button class="btn" data-age="yes">Yes, I am 21+</button><button class="btn outline" data-age="no">No</button></div>
    <p class="no">Sorry, you must be 21 or older. Please come back when you are.</p>
  </div>
</div>

<header class="site-header">
  <div class="header-inner">
  <div class="wrap header-row">
    <a class="brand" href="index.html" aria-label="Arundel Cellars &amp; Brewing Co. home"><img class="logo-dark" src="img/logo.png" alt="Arundel Cellars &amp; Brewing Co." width="673" height="261"><img class="logo-light" src="img/logo-light.png" alt="" aria-hidden="true" width="673" height="261"></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span></button>
    <nav class="nav" id="nav" aria-label="Main">{nav}<a class="btn gold" href="{SHOP}" target="_blank" rel="noopener">Buy Wine</a></nav>
  </div>
  </div>
</header>

<main>
{body}
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="grid">
      <div>
        <h4>Arundel Cellars &amp; Brewing Co.</h4>
        <p>Winery, brewery and cidery in a restored 1800s barn in Lake Erie Wine Country.</p>
        <p>{ADDRESS.replace(", North", "<br>North")}<br><a href="{PHONE_LINK}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p><a href="{FB}" target="_blank" rel="noopener">Facebook</a> · <a href="{IG}" target="_blank" rel="noopener">Instagram</a></p>
      </div>
      <div>
        <h4>Hours</h4>
        <ul>
          <li>Mon, Tue, Thu: 11am – 6pm</li>
          <li>Wed: 11am – 8pm</li>
          <li>Fri &amp; Sat: 11am – 9pm</li>
          <li>Sun: 12pm – 5pm</li>
        </ul>
      </div>
      <div>
        <h4>Visit</h4>
        <ul>
          <li><a href="menu.html">Food Menu</a></li>
          <li><a href="events.html">Events &amp; Music</a></li>
          <li><a href="visit.html">Hours &amp; Directions</a></li>
          <li><a href="visit.html#faq">FAQs</a></li>
          <li><a href="private-events.html">Private Events &amp; Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Shop &amp; Join</h4>
        <ul>
          <li><a href="{SHOP}" target="_blank" rel="noopener">Shop Wine Online</a></li>
                    <li><a href="mug-club.html">Mug Club</a></li>
          <li><a href="shop.html">Gift Cards &amp; Merch</a></li>
          <li><a href="{NEWS}" target="_blank" rel="noopener">Get Our Newsletter</a></li>
          <li><a href="about.html">About Us</a></li>
          <li><a href="jobs.html">Jobs</a></li>
        </ul>
      </div>
    </div>
    <div class="fine">
      Please drink responsibly. You must be 21+ to buy alcohol. ·
      <a href="privacy.html">Privacy &amp; Text Terms</a> · <a href="credits.html">Photo credits</a> · Last updated {TODAY_STAMP}
    </div>
  </div>
</footer>
<script src="assets/site.js?v={VER}"></script>
</body>
</html>
"""


# ---------------------------------------------------------------- PHOTO SLOTS
# One reusable function, slot(id), draws every photo place on the site.
# A real photo is used when img/site/<id lowercase>.jpg exists (made by _source/prep_images.py)
# and the id is not in BLOCKED. Otherwise a gray box shows the slot id, what the photo should
# show, and the slot's ratio. Plan: sk-channel/HANDOFF-ARUNDEL-WEBSITE (section 5).
BLOCKED = {
    "MENU-NACHOS", "MENU-FLATBREAD", "MENU-PLATTER",       # the photos we have show a different dish than the menu item
}
RATIO_CLASS = {"16:9": "r169", "4:3": "r43", "3:2": "r32", "1:1": "r11", "4:5": "r45", "3:4": "r34"}
# id: (ratio, smallest file wanted, what the photo should show)
SLOTS = {
    "HOME-HERO": ("16:9", "2400x1350", "Barn from the vineyard side at golden hour, patio with people, sign visible (also a 4:5 phone crop)"),
    "HOME-CARD-FOOD": ("4:3", "1200x900", "Meat and cheese platter and flatbread on the bar top, glass of wine beside"),
    "HOME-CARD-BEER": ("4:3", "1200x900", "Four-glass beer flight, tap handles soft behind"),
    "HOME-CARD-WINE": ("4:3", "1200x900", "Two glasses (red, white) with an Arundel bottle, label readable"),
    "HOME-CARD-MUSIC": ("4:3", "1200x900", "Indoor band playing, crowd at tables"),
    "HOME-MUGCLUB": ("1:1", "1080x1080", "Full 20 oz Mug Club glass on the bar"),
    "HOME-INSIDE": ("3:2", "1800x1200", "Wide inside shot of the barn, busy afternoon, beams visible"),
    "VISIT-EXTERIOR": ("3:2", "1800x1200", "Front of the building and road sign as you pull in, parking visible"),
    "VISIT-PATIO": ("3:2", "1800x1200", "Patio / open area behind the barn, a dog on a leash"),
    "MENU-HERO": ("16:9", "2400x1350", "Overhead of 4-5 dishes on the bar"),
    "MENU-SPECIALS-ART": ("4:5", "as live", "Seasonal specials card (Winter now, Spring next)"),
    "MENU-PLATTER": ("1:1", "1080x1080", "Meat and cheese platter close-up"),
    "MENU-NACHOS": ("1:1", "1080x1080", "Pulled pork nachos"),
    "MENU-FLATBREAD": ("1:1", "1080x1080", "Pepperoni flatbread on a board"),
    "MENU-SANDWICH": ("1:1", "1080x1080", "Panini cut in half, chips"),
    "MENU-SALAD": ("1:1", "1080x1080", "A salad from the menu"),
    "BEER-HERO": ("16:9", "2400x1350", "The 12-tap wall, handles in focus"),
    "BEER-FLIGHT": ("4:3", "1200x900", "Flight paddle, 4 x 6 oz, different colors"),
    "BEER-GROWLER": ("1:1", "1080x1080", "2 L growler and 32 oz crowler can side by side"),
    "BEER-CIDER": ("1:1", "1080x1080", "Caramel Apple cider in a glass, apples nearby"),
    "WINE-HERO": ("16:9", "2400x1350", "Vineyard rows with Lake Erie behind, late summer"),
    "WINE-TASTING": ("4:3", "1200x900", "Wine flight being poured at the bar"),
    "EVENTS-HERO": ("16:9", "2400x1350", "Outdoor summer concert from the air, crowd and stage"),
    "EVENTS-SUNDAY": ("4:3", "1200x900", "Acoustic duo indoors, Sunday afternoon"),
    "EVENTS-FRIDAY": ("4:3", "1200x900", "Full band Friday night, warm lights"),
    "EVENTS-BLOSSOM": ("4:3", "1200x900", "Vendors and music in the vineyard (Blossom Festival)"),
    "MUG-HERO": ("16:9", "as live", "2027 Mug Club hero art"),
    "MUG-GLASS": ("1:1", "1080x1080", "The collectible glass on its own"),
    "MUG-SHIRT": ("1:1", "1080x1080", "2027 member shirt"),
    "MUG-MEMBERS": ("3:2", "1800x1200", "Members toasting at the bar on a Wednesday"),
    "PRIV-HERO": ("16:9", "2400x1350", "Room set for a party, tables and lights"),
    "PRIV-SPACE-1": ("3:2", "1800x1200", "A bookable area, empty and set up"),
    "PRIV-SPACE-2": ("3:2", "1800x1200", "A second bookable area, empty and set up"),
    "PRIV-PARTY": ("4:5", "1080x1350", "A group celebrating (shower, birthday)"),
    "ABOUT-2012": ("3:2", "as live", "The old barn in 2012"),
    "ABOUT-2014": ("3:2", "as live", "The barn after the remodel, 2014"),
    "ABOUT-PARTNERS": ("3:2", "1800x1200", "The partners together in the barn"),
    "ABOUT-BREWER": ("4:5", "1080x1350", "Grape harvest or press day"),
    "MADE-WINE": ("4:5", "1080x1350", "Wine being made or bottled"),
    "MADE-BEER": ("4:5", "1080x1350", "Beer being made: brewhouse, kegs, tanks"),
    "MADE-CIDER": ("4:5", "1080x1350", "Apples going to the press"),
    "ABOUT-VINEYARD": ("3:2", "1800x1200", "Grapes on the vine, close, harvest time"),
    "SHOP-GIFTCARD": ("3:2", "as live", "Gift card art"),
    "SHOP-ITEM-1": ("1:1", "1080x1080", "A merch item on a plain background (from Shopify)"),
    "SHOP-ITEM-2": ("1:1", "1080x1080", "A merch item on a plain background (from Shopify)"),
    "SHOP-ITEM-3": ("1:1", "1080x1080", "A merch item on a plain background (from Shopify)"),
    "JOBS-TEAM": ("3:2", "1800x1200", "Staff behind the bar, smiling"),
}
for _i in range(1, 7):
    SLOTS[f"HOME-IG-{_i}"] = ("1:1", "600x600", "Latest Instagram post (fills itself from Instagram later)")
# Real images that already exist in the draft (the old photos from the current website).
REAL_FILE = {"ABOUT-2012": "img/old-arundel-2012.jpg", "ABOUT-2014": "img/arundel-2014.jpg"}
# Plain description of each real photo (alt text). Only describe what is in the photo.
ALT = {
    "HOME-CARD-MUSIC": "Solo acoustic singer with guitar on the stage in front of the stone wall",
    "HOME-MUGCLUB": "Large glass mug of beer outdoors with the red barn behind",
    "HOME-HERO": "The red Arundel barn and covered patio seen from the gravel parking lot on a sunny day",
    "HOME-CARD-FOOD": "Chicken nachos and a bowl of fruit on a patio table, with a glass of red wine and a pink drink",
    "HOME-CARD-BEER": "A flight of four beers and ciders in Arundel glasses, from dark to light",
    "HOME-CARD-WINE": "Three Arundel wine bottles with heart labels and two wine glasses on a bar, wood beams behind",
    "VISIT-EXTERIOR": "The red Arundel barn with its covered patio and gravel parking area",
    "VISIT-PATIO": "The outdoor patio with picnic tables, red umbrellas and a stone wall",
    "MENU-SANDWICH": "A panini cut in half with potato chips in a red checkered basket, next to a mug",
    "MENU-SALAD": "A strawberry salad with feta and nuts, with two beers behind it",
    "MENU-SPECIALS-ART": "The Winter Specials menu card with plates, starters, soups, dessert and winter cocktails",
    "BEER-FLIGHT": "A paddle of four beers in Arundel glasses, dark to light, on a wooden bar",
    "BEER-GROWLER": "A 2 liter Arundel growler and an Arundel can next to a glass of hazy beer",
    "BEER-CIDER": "A glass of cider with green apples and caramel drizzle",
    "WINE-TASTING": "Wine being poured into two Arundel wine glasses outside, with vines behind",
    "ABOUT-VINEYARD": "A cluster of dark grapes on the vine",
    "ABOUT-2012": "The barn in 2012, before the remodel",
    "ABOUT-2014": "The barn after the remodel in 2014",
    "HOME-INSIDE": "Inside the barn: stone wall, dark wood posts, bar and tables under the wooden beams (empty room)",
    "PRIV-SPACE-1": "Inside the barn: stone wall, dark wood posts, bar and tables under the wooden beams (empty room)",
    "PRIV-SPACE-2": "The lawn beside the vineyard with picnic tables and red umbrellas on a sunny day",
    "PRIV-HERO": "The red Arundel barn at dusk in winter, lit up with warm lights along the covered patio",
    "PRIV-PARTY": "Two hands toasting with Arundel wine glasses of rosé outdoors",
    "ABOUT-PARTNERS": "A group of eight people posing together in front of the stone wall at the barn's opening",
    "ABOUT-BREWER": "Bins of freshly picked grapes at harvest, ready for the press",
    "MADE-WINE": "Rose-colored wine flowing through a clear pipe on the bottling line",
    "MADE-BEER": "A pressure gauge on a steel keg during carbonation testing",
    "MADE-CIDER": "Apples tumbling from a crate on the way to the press",
    "BEER-HERO": "Two pints of Arundel beer, one golden and one amber, in front of a crackling fireplace",
    "WINE-HERO": "A row of eight Arundel wine bottles, white to red, on a stone wall in front of the red barn",
    "EVENTS-HERO": "A crowd dancing and sitting at a summer evening event under the covered pavilions and tent in the vineyard",
    "EVENTS-SUNDAY": "Two musicians with guitars standing on the lawn in front of the red barn and vines",
    "EVENTS-FRIDAY": "The stage in front of the stone wall with a drum kit, guitar and teal stage lights",
    "EVENTS-BLOSSOM": "Grapevine blossoms in bloom against a blue sky with clouds",
    "MENU-HERO": "Antipasto salad, a Cuban roast pork sandwich in a red checkered basket, caramel cheesecake and a pink drink on a patio table",
    "MUG-HERO": "A full pint of amber Arundel beer on the bar, with empty glasses lined up behind it",
    "MUG-GLASS": "A cold pint of golden Arundel beer on the bar next to an Arundel can",
    "MUG-SHIRT": "A red Arundel Cellars & Brewing Co. t-shirt with a hop logo, folded on top of other shirts",
    "MUG-MEMBERS": "Two people holding up a red drink and a golden beer in plastic cups at the vineyard",
    "JOBS-TEAM": "Six team members in Arundel hoodies and shirts smiling together at a tasting event table",
    "SHOP-GIFTCARD": "A red and a black Arundel gift card with a bottle, a wine glass and a pinecone on faux snow",
    "SHOP-ITEM-1": "Two Arundel trucker hats with leather logo patches, one black and one tan, on a wooden log",
    "SHOP-ITEM-2": "A red and a blue Arundel hoodie hanging on a wooden wall, 'Unlock the Experience' on the sleeve",
    "SHOP-ITEM-3": "Two Arundel Cellars & Brewing Co. t-shirts with round logos, one light blue and one tan",
    "HOME-IG-1": "An Arundel pint of dark beer on a white pumpkin with fall mums and cornstalks",
    "HOME-IG-2": "Two Arundel glasses of blueberry and strawberry cider on a picnic table, red barn behind",
    "HOME-IG-3": "An Arundel glass of kiwi hard cider with sliced kiwi in front of the pavilion",
    "HOME-IG-4": "Two Arundel snapback hats on a wooden table with the vineyard behind",
    "HOME-IG-5": "An Arundel glass of cider with orange slices and cranberries",
    "HOME-IG-6": "A bottle of Blossom white wine and a glass of wine with a plate of small bites on the bar",
}
# Photographer credit shown on credits.html for slots that use an outside photographer's photo (hired by Arundel, permission OK per Adam 12/21).
CREDIT_KLECK = {"HOME-INSIDE", "PRIV-SPACE-1", "ABOUT-PARTNERS"}
SLOT_USED = {}  # id -> "photo" or "placeholder" (filled while pages render)

def _file_for(sid):
    if sid in BLOCKED:
        return None
    if sid in REAL_FILE and (OUT / REAL_FILE[sid]).exists():
        return REAL_FILE[sid]
    f = f"img/site/{sid.lower()}.jpg"
    if not (OUT / f).exists():
        return None
    import hashlib
    return f + "?v=" + hashlib.md5((OUT / f).read_bytes()).hexdigest()[:8]

def slot(sid, ratio=None, what=None, size=None, cls="", pos=None, hero=False):
    """One photo place. Real photo if we have one, else a gray box with the slot id and what it should show."""
    r0, s0, w0 = SLOTS.get(sid, ("3:2", "", ""))
    ratio, size, what = ratio or r0, size or s0, what or w0
    rc = "" if hero else RATIO_CLASS.get(ratio, "r32")
    f = _file_for(sid)
    SLOT_USED[sid] = "photo" if f else "placeholder"
    if f:
        style = f' style="object-position:{pos}"' if pos else ""
        return (f'<figure class="slot {rc} {cls}" data-slot="{sid}"><img src="{f}" alt="{esc(ALT.get(sid, what))}" '
                f'loading="lazy"{style}></figure>')
    note = f'{ratio}{" · " + size if size else ""}'
    return (f'<div class="slot empty {rc} {cls}" data-slot="{sid}" role="img" aria-label="Photo to come: {esc(what)}">'
            f'<div><b>{sid}</b><span>{esc(what)}</span></div><i>{note}</i></div>')

def hero2(sid, inner, short=False):
    """Big photo banner (real photo or gray box) with the headline over it."""
    return (f'<section class="hero2{" short" if short else ""}"><div class="hero-media">{slot(sid, hero=True)}</div>'
            f'<div class="hero-over"><div class="wrap">{inner}</div></div></section>')

# ---------------------------------------------------------------- SHEET DATA
# The events/menu Google Sheet is the source of truth. Each tab is read as CSV:
# from a published-CSV URL in env ARUNDEL_<TAB>_CSV_URL if set, else data/<tab>.csv.
# Only rows with Status = Approved are shown on the site.
import csv, io, os, html as _html, datetime as _dt, urllib.request
DATA = OUT / "data"
TODAY = _dt.date.today()

def load(tab):
    url = os.environ.get(f"ARUNDEL_{tab.upper()}_CSV_URL")
    if url:
        with urllib.request.urlopen(url, timeout=30) as r:
            text = r.read().decode("utf-8-sig")
    else:
        text = (DATA / f"{tab}.csv").read_text(encoding="utf-8-sig")
    rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in row.items()}
            for row in csv.DictReader(io.StringIO(text))]
    return [r for r in rows if r.get("status", "").lower() == "approved"]

def esc(s):
    return _html.escape(s or "", quote=True)

def money(p):
    p = (p or "").replace("$", "").strip()
    if not p:
        return ""
    try:
        v = float(p)
    except ValueError:
        return esc(p)
    return f"{v:.2f}" if v != int(v) else str(int(v))

MENU_ROWS, DRINK_ROWS, SPECIAL_ROWS, EVENT_ROWS = load("menu"), load("drinks"), load("specials"), load("events")
NEEDS_PRICE = [r["item"] for r in MENU_ROWS + DRINK_ROWS if r.get("price_check", "").upper().startswith(("NEEDS", "CONFIRM"))]

# ---------------------------------------------------------------- MENU
def item(name, price, desc=""):
    d = f"<p>{esc(desc)}</p>" if desc else ""
    p = money(str(price))
    pr = f'<span class="price">${p}</span>' if p else ""
    return f'<div class="item"><h3>{esc(name)}</h3>{pr}{d}</div>'

SECTION_NOTES = {
    "Salad": '<p class="cat-note" style="margin-top:12px"><b>Dressings:</b> Ranch, Italian, Balsamic Vinaigrette, Thousand Island, Toasted Sesame Ginger</p>',
    "Sandwiches & Wraps": '<p class="cat-note">Served with kettle chips. Swap for a side salad for $3.</p>',
}

def specials_html():
    return "".join(f'<div class="special"><b>{esc(r["day"])}</b>{esc(r["text"])}</div>' for r in SPECIAL_ROWS)

price_note = (f'<div class="note"><strong>Draft note:</strong> {len(NEEDS_PRICE)} prices still need the 12/15 approved price '
              f'(marked in the sheet): {esc(", ".join(NEEDS_PRICE))}. Prices do not include 6% PA sales tax.</div>'
              if NEEDS_PRICE else "")

# ---------------------------------------------------------------- BEER & CIDER (tap list from the sheet's "taps" tab)
def load_taps():
    url = os.environ.get("ARUNDEL_TAPS_CSV_URL")
    p = DATA / "taps.csv"
    if url:
        with urllib.request.urlopen(url, timeout=30) as r:
            text = r.read().decode("utf-8-sig")
    elif p.exists():
        text = p.read_text(encoding="utf-8-sig")
    else:
        return []
    rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in row.items()}
            for row in csv.DictReader(io.StringIO(text))]
    rows = [r for r in rows if r.get("status", "").lower() in ("on tap", "coming soon") and r.get("name")]
    def key(r):
        try: return (r["status"].lower() != "on tap", int(r.get("tap") or 99))
        except ValueError: return (r["status"].lower() != "on tap", 99)
    return sorted(rows, key=key)

UNTAPPD = "https://untappd.com/ArundelCellarsAndBrewingCo"
import urllib.parse, json as _json, re as _re, time as _time
# Untappd fill-in: for each tap, find its Untappd page (the untappd column, or a name match on our
# brewery's beer list) and fill any blank style / abv / description, plus IBU and rating.
# A few page reads per build, cached 7 days in data/untappd-cache.json. Sheet values always win.
_UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
_CACHE_F = DATA / "untappd-cache.json"
_CACHE = _json.loads(_CACHE_F.read_text()) if _CACHE_F.exists() else {}

def _get(url):
    c = _CACHE.get(url)
    if c and _time.time() - c["t"] < 7 * 86400:
        return c["html"]
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=_UA), timeout=20) as r:
            h = r.read().decode("utf-8", "replace")
    except Exception as e:
        print("untappd read failed:", url, e)
        return c["html"] if c else ""
    _CACHE[url] = {"t": _time.time(), "html": h}
    return h

def _txt(x):
    return _html.unescape(_re.sub(r"<[^>]+>", "", x or "")).replace("Show Less", "").strip()

def _norm(n):
    return _re.sub(r"[^a-z0-9]", "", (n or "").lower())

def untappd_fill(rows):
    if not rows:
        return rows
    lst = _get(UNTAPPD + "/beer")
    names = {}
    for href, name in _re.findall(r'href="(/b/[^"]+)"[^>]*>([^<]+)<', lst):
        names.setdefault(_norm(_txt(name)), "https://untappd.com" + href)
    for r in rows:
        url = r.get("untappd") or names.get(_norm(r.get("name")))
        if not url:
            continue
        r["untappd"] = url
        h = _get(url)
        f = {}
        for k in ("style", "abv", "ibu"):
            m = _re.search(r'<p class="%s">(.*?)</p>' % k, h, _re.S)
            f[k] = _txt(m.group(1)) if m else ""
        m = _re.search(r'class="beer-descrption-read-less"[^>]*>(.*?)</div>', h, _re.S)
        f["description"] = _txt(m.group(1)) if m else ""
        m = _re.search(r'<span class="num">\(([\d.]+)\)', h)
        f["rating"] = m.group(1) if m else ""
        f["abv"] = f["abv"].replace(" ABV", "").replace("N/A", "").strip()
        f["ibu"] = f["ibu"].replace("N/A", "").strip()
        for k in ("abv", "ibu"):
            if not _re.search(r"\d", f[k]):
                f[k] = ""
        for k, v in f.items():
            if v and not r.get(k):
                r[k] = v
    _CACHE_F.write_text(_json.dumps(_CACHE))
    return rows

TAP_ROWS = load_taps() if os.environ.get("UNTAPPD_FILL") == "0" else untappd_fill(load_taps())  # the sheet fills Untappd itself; the GitHub job sets UNTAPPD_FILL=0

def tap_cards(kind_filter):
    out = []
    for r in TAP_ROWS:
        if (r.get("kind", "").lower() == "cider") != (kind_filter == "cider"):
            continue
        meta = " · ".join(x for x in (r.get("style"), (r["abv"] + ("" if r["abv"].endswith("%") else "%")) if r.get("abv") else "",
                                       (r["ibu"] + " IBU") if r.get("ibu") else "", (f'Untappd rating {r["rating"]} / 5') if r.get("rating") else "") if x)
        soon = '<span class="tag">Coming soon</span> ' if r["status"].lower() == "coming soon" else ""
        pr = f'<span class="price">${money(r["price"])}</span>' if r.get("price") else ""
        pour = f' ({esc(r["pour"])})' if r.get("pour") else ""
        d = f"<p>{esc(r.get('description'))}</p>" if r.get("description") else ""
        ut = r.get("untappd") or ("https://untappd.com/search?q=" + urllib.parse.quote_plus("Arundel " + r["name"]))
        link = f'<p><a class="more" href="{esc(ut)}" target="_blank" rel="noopener">See it on Untappd</a></p>'
        out.append(f'<div class="item"><h3>{soon}{esc(r["name"])}{pour}</h3>{pr}<p class="cat-note">{esc(meta)}</p>{d}{link}</div>')
    return "".join(out) or '<p class="cat-note">Ask your bartender what is pouring today.</p>'

# ---------------------------------------------------------------- EVENTS
def _d(s):
    s = (s or "").strip()
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y"):
        try:
            return _dt.datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return None

UPCOMING = sorted((r for r in EVENT_ROWS if _d(r.get("date", "")) and _d(r["date"]) >= TODAY), key=lambda r: r["date"])
CLOSED = [r for r in UPCOMING if r.get("type", "").lower() == "closed"]

def _label(r, wd):
    d = _d(r["date"])
    return f"{wd} {d.month}/{d.day}"

def series(kind, wd_num, wd):
    rows = [r for r in UPCOMING if r.get("type", "").lower() == kind]
    rows += [r for r in CLOSED if _d(r["date"]).weekday() == wd_num]
    rows.sort(key=lambda r: r["date"])
    return [(_label(r, wd), "Closed" if r.get("type", "").lower() == "closed" else r.get("performer") or r.get("title", ""))
            for r in rows[:12]]

FRI, SUN = series("friday music", 4, "Fri"), series("sunday music", 6, "Sun")
SPECIAL_EVENTS = [r for r in UPCOMING if r.get("type", "").lower() not in ("friday music", "sunday music", "closed")]

def sched(rows):
    if not rows:
        return '<li><span>More dates soon</span><span></span></li>'
    return "".join(
        f'<li class="{"closed" if b == "Closed" else ""}"><span>{esc(d)}</span><span>{esc(b)}</span></li>' for d, b in rows)

def event_cards():
    out = []
    for r in SPECIAL_EVENTS:
        d = _d(r["date"])
        when = d.strftime("%B ") + str(d.day) + d.strftime(", %Y")
        t = " – ".join(x for x in (r.get("start"), r.get("end")) if x)
        img = r.get("photo") or "img/ig_33.jpg"
        link = f'<a class="btn" href="{esc(r["link"])}" target="_blank" rel="noopener">Details</a>' if r.get("link") else ""
        out.append(f'<div class="card"><div class="img" style="background-image:url(\'{esc(img)}\')"></div>'
                   f'<div class="body"><p class="eyebrow">{when}{" · " + esc(t) if t else ""}</p><h3>{esc(r.get("title") or r.get("performer"))}</h3>'
                   f'<p>{esc(r.get("description", ""))}</p>{link}</div></div>')
    return "".join(out)

# ---------------------------------------------------------------- WINE CLUB (restyled from 'Arundel Wine Club page.html')
def _ico(paths):
    return ('<svg class="ico" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + paths + '</svg>')
ICON = {
    "flight": _ico('<path d="M4 4h4l-.5 5a1.5 1.5 0 0 1-3 0z"/><path d="M6 10.5V18M4.5 18h3"/><path d="M10 4h4l-.5 5a1.5 1.5 0 0 1-3 0z"/><path d="M12 10.5V18M10.5 18h3"/><path d="M16 4h4l-.5 5a1.5 1.5 0 0 1-3 0z"/><path d="M18 10.5V18M16.5 18h3"/><path d="M3 21h18"/>'),
    "tag": _ico('<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.3"/><path d="M10 16l6-6"/>'),
    "party": _ico('<circle cx="8" cy="8" r="2.5"/><circle cx="16" cy="8" r="2.5"/><path d="M3.5 19a4.5 4.5 0 0 1 9 0M11.5 19a4.5 4.5 0 0 1 9 0"/>'),
    "star": _ico('<path d="M12 3.5l2.6 5.3 5.8.8-4.2 4.1 1 5.8L12 16.8l-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z"/>'),
    "ticket": _ico('<path d="M3 8V6h18v2a2 2 0 0 0 0 4v2a2 2 0 0 0 0 4v0H3v-4a2 2 0 0 0 0-4z" transform="translate(0 -1)"/><path d="M14 6v12" stroke-dasharray="2 2"/>'),
    "mug": _ico('<path d="M5 6h10v12a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2z"/><path d="M15 9h2.5a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H15"/><path d="M8 9v8M11.5 9v8"/>'),
    "gift": _ico('<rect x="3.5" y="9" width="17" height="11" rx="1"/><path d="M2.5 9h19M12 9v11"/><path d="M12 9C9 9 7 7.5 7.5 5.5S11 5 12 9zM12 9c3 0 5-1.5 4.5-3.5S13 5 12 9z"/>'),
}
def bottles(names):
    return "".join(f'<img src="img/wines/{_slug(n)}.jpg" alt="{n} bottle">' for n in names)

wineclub = f"""
<section class="hero short" style="background-image:url('img/ig_77.jpg')">
  <div class="wrap">
    <h1>The Arundel Wine Club</h1>
    <p>Four of our wines, four times a year, plus member perks every time you visit. No fee to join. Cancel anytime.</p>
    <div class="btn-row"><a class="btn gold" href="#clubs">Choose Your Club</a></div>
  </div>
</section>

<section class="section" id="clubs">
  <div class="wrap">
    <div class="offer">
      <div class="offer-ico">{ICON['gift']}</div>
      <div>
        <p class="eyebrow">Founding Member offer</p>
        <p class="offer-text">Join by <b>February 1, 2027</b> and get a <b>free bottle</b> with your first shipment.</p>
        <span class="ph">[PLACEHOLDER – board to approve]</span>
      </div>
    </div>

    <div class="center"><h2>Pick your club</h2>
    <p class="lead">Every shipment has 4 bottles. Choose your own wines, or let us pick for you. Pick them up at a members' party or have them shipped.</p></div>
    <div class="grid two" style="margin-top:24px">
      <div class="tier">
        <div class="tier-bottles">{bottles(["Blossom", "Wild Child", "Young Love"])}</div>
        <h3>Sweet Club</h3>
        <p class="tag">Our sweet and semi-sweet wines</p>
        <p class="price">about $47 <small>/ shipment</small></p>
        <ul class="ticks"><li>4 bottles each shipment</li><li>February, May, August, November</li><li>10% below tasting room prices</li><li>All member perks below</li></ul>
        <a class="btn" data-join href="{SHOP}" target="_blank" rel="noopener">Join the Sweet Club</a>
      </div>
      <div class="tier dry">
        <div class="tier-bottles">{bottles(["Noiret", "Handsome Cab", "Riesling"])}</div>
        <h3>Dry Club</h3>
        <p class="tag">Our dry reds and whites</p>
        <p class="price">about $65–75 <small>/ shipment</small></p>
        <ul class="ticks"><li>4 bottles each shipment</li><li>February, May, August, November</li><li>10% below tasting room prices</li><li>All member perks below</li></ul>
        <a class="btn gold" data-join href="{SHOP}" target="_blank" rel="noopener">Join the Dry Club</a>
      </div>
    </div>
    <p class="center" style="margin-top:10px;color:var(--muted);font-size:.85rem">Bottles shown are examples. {ph("confirm which wines go in each club")}</p>

    <div class="helper">
      <h3>Not sure which club?</h3>
      <p>Love <b>Wild Child</b> or <b>Young Love</b>? Try the <b>Sweet Club</b>.<br>
      Prefer <b>Chambourcin</b> or <b>Riesling</b>? Try the <b>Dry Club</b>.<br>
      <span class="ph">[PLACEHOLDER – confirm sweet/dry styles]</span></p>
      <p>Still not sure? Ask for a tasting flight at the bar. Our staff will help you choose.</p>
    </div>

    <div class="note" style="margin-top:24px"><strong>Draft note:</strong> Join buttons go to the Vinoshipper shop for now. <b>Plan:</b> build the Vinoshipper club sign-up form into this page (Vinoshipper Injector) instead of linking out, so sign-ups from each bartender's QR link can be counted for the staff leaderboard.</div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="center"><h2>Member perks</h2><p class="lead">Good every time you visit, all year.</p></div>
    <div class="grid three" style="margin-top:24px">
      <div class="perk"><div class="icon">{ICON['flight']}</div><h3>Free flight for two</h3><p>A free tasting flight for you and one guest on every visit.</p></div>
      <div class="perk"><div class="icon">{ICON['tag']}</div><h3>10% off bottles</h3><p>Save on every bottle you buy, in the tasting room or online.</p></div>
      <div class="perk"><div class="icon">{ICON['party']}</div><h3>Pickup parties</h3><p>A members' party each quarter with food, music, and new releases.</p></div>
      <div class="perk"><div class="icon">{ICON['star']}</div><h3>First access</h3><p>Be first to try barrel-aged and limited wines.</p></div>
      <div class="perk"><div class="icon">{ICON['ticket']}</div><h3>Event savings</h3><p>Member pricing on tickets for Arundel events.</p></div>
      <div class="perk"><div class="icon">{ICON['mug']}</div><h3>Mug Club bonus</h3><p>Join both clubs and save on your Mug Club membership.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="center"><h2>How it works</h2><p class="lead">Joining takes two minutes.</p></div>
    <div class="grid three steps" style="margin-top:20px">
      <div class="step"><h3>Choose a club</h3><p>Sweet or Dry. Sign up online or ask at the bar.</p></div>
      <div class="step"><h3>Pick your wines</h3><p>A week before each shipment we email you our picks. Keep them, or swap in any wines you like.</p></div>
      <div class="step"><h3>Pick up or ship</h3><p>Come to the members' party, pick up any time, or have it shipped to you.</p></div>
    </div>
    <p class="center" style="margin-top:12px">Next pickup party: {ph("date and time")}</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="cta" style="background-image:linear-gradient(rgba(74,20,32,.84),rgba(74,20,32,.84)),url('img/ig_78.jpg')">
      <p class="eyebrow" style="color:#f5d9a4">Holiday gift idea</p>
      <h2>Give it as a gift</h2>
      <p>A Wine Club membership is a gift they will enjoy all year. Ask at the bar, or call us at <b>{PHONE}</b>.</p>
      <div class="btn-row"><a class="btn gold" href="{PHONE_LINK}">Call {PHONE}</a><a class="btn ghost" href="visit.html">Visit Us</a></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap" style="max-width:780px">
    <h2 class="center">Questions</h2>
    <details><summary>Is there a fee to join?</summary><p>No. You only pay for your wine each shipment. You can cancel anytime.</p></details>
    <details><summary>Can I choose my wines?</summary><p>Yes. About a week before each shipment we email you our picks. Click the link to swap in any wines you like. If you do nothing, we send our picks. You can also switch between the Sweet and Dry clubs.</p></details>
    <details><summary>Do I have to pick up my wine?</summary><p>No. You can pick up at the members' party, pick up any time during open hours, or have it shipped. Shipping costs extra.</p></details>
    <details><summary>When is my card charged?</summary><p>When your shipment is ready, in February, May, August, and November. We email you before each one.</p></details>
    <details><summary>Can I give it as a gift?</summary><p>Yes. A wine club membership makes a great gift. Ask at the bar or call us at {PHONE}.</p></details>
    <details><summary>Do I have to be 21?</summary><p>Yes. Members and anyone picking up or receiving wine must be 21 or older.</p></details>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="cta">
      <h2>Ready to join?</h2>
      <p>Sign up online, or ask any of our staff on your next visit.</p>
      <div class="btn-row">
        <a class="btn gold" data-join href="{SHOP}" target="_blank" rel="noopener">Join the Sweet Club</a>
        <a class="btn gold" data-join href="{SHOP}" target="_blank" rel="noopener">Join the Dry Club</a>
      </div>
    </div>
    <p class="center" style="margin-top:16px;color:var(--muted);font-size:.9rem">Prices are about 10% below tasting room prices and change with the wines in each shipment. PA sales tax applies. Shipping is extra. Must be 21+.</p>
  </div>
</section>
<script>
// Bartender QR codes add ?utm_source=...&utm_campaign=<name>. Keep those tags on the Join links.
(function(){{var q=new URLSearchParams(location.search),t=[];q.forEach(function(v,k){{if(k.indexOf('utm_')===0)t.push([k,v])}});
if(!t.length)return;document.querySelectorAll('a[data-join]').forEach(function(a){{try{{var u=new URL(a.href);t.forEach(function(p){{u.searchParams.set(p[0],p[1])}});a.href=u.toString()}}catch(e){{}}}});}})();
</script>
"""

# ---------------------------------------------------------------- PRIVACY (copied from current privacy-policy.html)
privacy = f"""
<section class="section">
  <div class="wrap" style="max-width:800px">
    <h1>Privacy &amp; Text Message Terms</h1>
    <div class="note"><strong>Draft note:</strong> Copied from the current Privacy Policy page, which only has text-message terms. It has a broken "[Link to SMS privacy policy]" and lists Adam@arundelcellars.com as the contact. A real privacy policy should be added. {ph("full privacy policy")}</div>
    <p><b>Arundel Cellars &amp; Brewing Co.</b> · 11727 E Main Rd, North East, PA 16428-3635</p>
    <h3>General</h3>
    <p>When you opt in to the service, we will send you a message to confirm your signup.</p>
    <p>By opting in to messages, you agree to receive recurring automated marketing and informational text messages from Arundel Cellars &amp; Brewing Co. Automated messages may be sent using an automatic telephone dialing system to the mobile telephone number you provided when signing up or any other number that you designate.</p>
    <p>Message frequency varies, and additional mobile messages may be sent periodically based on your interaction with Arundel Cellars &amp; Brewing Co. Arundel Cellars &amp; Brewing Co. reserves the right to alter the frequency of messages sent at any time to increase or decrease the total number of sent messages. Arundel Cellars &amp; Brewing Co. also reserves the right to change the short code or phone number where messages are sent.</p>
    <p>Message and data rates may apply. If you have any questions about your text plan or data plan, it is best to contact your wireless provider. Your wireless provider is not liable for delayed or undelivered messages.</p>
    <p>Your consent to receive marketing messages is not a condition of purchase.</p>
    <h3>Carriers</h3><p>Carriers are not liable for delayed or undelivered messages.</p>
    <h3>Cancellation</h3><p>You can cancel any time by texting "STOP". After you send the SMS message "STOP", we will send you a message to confirm that you have been unsubscribed and no more messages will be sent. If you would like to receive messages from Arundel Cellars &amp; Brewing Co. again, just sign up as you did the first time and we will start sending messages to you again.</p>
    <h3>Info</h3><p>Text "HELP" at any time and we will respond with instructions on how to unsubscribe. For support, email us at {ph("support email")}.</p>
    <h3>Transfer of Number</h3><p>You agree that before changing your mobile number or transferring your mobile number to another individual, you will either reply "STOP" from the original number or notify us of your old number at {ph("support email")}. The duty to inform us based on the above events is a condition of using this service to receive messages.</p>
    <h3>Privacy</h3><p>If you have any questions about your data or our privacy practices, please see our {ph("SMS privacy policy link")}.</p>
    <h3>Messaging Terms Changes</h3><p>We reserve the right to change or terminate our messaging program at any time. We also reserve the right to update these Messaging Terms at any time. Such changes will be effective immediately upon posting. Your continued enrollment following such changes shall constitute your acceptance of such changes.</p>
  </div>
</section>
"""

SECTION_SLOTS = {"Shareables": ["MENU-PLATTER", "MENU-NACHOS"], "Flatbreads": ["MENU-FLATBREAD"],
                 "Sandwiches & Wraps": ["MENU-SANDWICH"], "Salad": ["MENU-SALAD"], "Salads": ["MENU-SALAD"]}

def menu_sections(rows, key, extra=None, slots=None):
    order, groups = [], {}
    for r in rows:
        g = r.get(key, "")
        if g not in groups:
            order.append(g); groups[g] = []
        groups[g].append(r)
    out = []
    for g in order:
        note = SECTION_NOTES.get(g, "")
        body = "".join(item(r["item"] + (f" ({r['size']})" if r.get("size") else ""), r.get("price", ""), r.get("description", "")) for r in groups[g])
        pics = ""
        if slots and g in slots:
            pics = '<div class="slot-row">' + "".join(slot(s) for s in slots[g]) + "</div>"
        out.append(f'<div class="menu-cat"><h2>{esc(g)}</h2>{pics}{note if g != "Salad" else ""}{body}{note if g == "Salad" else ""}</div>')
    return "".join(out)


# ---------------------------------------------------------------- NEW SITEMAP PAGES
SPECIALS_LABEL = "Winter Specials"   # becomes "Spring Specials" later (sheet settings tab planned)
FOOD_HOURS = "Food is served every day, from open to close."
# Menu rows whose section starts with "Winter Specials - " are the seasonal menu; the rest is the regular menu.
SEASONAL_ROWS = [dict(r, section=r["section"].split(" - ", 1)[1]) for r in MENU_ROWS if r["section"].startswith(SPECIALS_LABEL + " - ")]
REGULAR_ROWS = [r for r in MENU_ROWS if not r["section"].startswith(SPECIALS_LABEL + " - ")]

def menu_switch(here):
    """Food and drinks are two separate menus; this row of buttons on both pages switches between them."""
    pages = [("menu.html", "Food Menu"), ("beer-cider.html", "Beer &amp; Cider Menu"), ("wine.html", "Wines")]
    return ('<div class="btn-row" style="justify-content:center;margin-bottom:32px">' + "".join(
        f'<a class="btn{"" if h == here else " outline"}" href="{h}"{" aria-current=page" if h == here else ""}>{t}</a>' for h, t in pages) + "</div>")

def _time(r):
    def one(t):
        t = (t or "").replace(":00", "").replace(" ", "").lower()
        return t
    a, b = one(r.get("start")), one(r.get("end"))
    return f"{a}–{b}" if a and b else a

def next_events(n=3):
    rows = [r for r in UPCOMING if r.get("type", "").lower() != "closed"][:n]
    out = []
    for r in rows:
        d = _d(r["date"])
        wd = d.strftime("%a")
        who = r.get("performer") or r.get("title") or ""
        out.append(f'<div class="ev"><div class="ev-date"><b>{wd}</b>{d.month}/{d.day}</div>'
                   f'<div><a class="stretch" href="events.html"><b>{esc(who)}</b></a><br><span class="cat-note">{esc(_time(r))}</span></div></div>')
    return "".join(out) or '<p class="cat-note">New dates soon.</p>'

# ---------------------------------------------------------------- HOME
home = f"""
{hero2("HOME-HERO", f'''<p class="eyebrow" style="color:#f5d9a4">North East, PA · Lake Erie Wine Country</p>
    <h1>Unlock the Experience</h1>
    <p>Wine, beer and cider made right here. Good food, live music and good times with friends.</p>
    <div class="btn-row">
      <a class="btn gold" href="menu.html">See the Menu</a>
      <a class="btn ghost" href="events.html">Who's Playing</a>
      <a class="btn ghost" href="mug-club.html">Join the Mug Club</a>
    </div>''')}

<section class="quick">
  <div class="wrap">
    <div><b>Open today</b><span id="today-hours">See hours below</span> · <a href="visit.html">All hours</a></div>
    <div><b>Live music</b>Local bands on stage · <a href="events.html">Who's playing</a></div>
    <div><b>{SPECIALS_LABEL}</b>Our seasonal menu · <a href="menu.html#specials">See the specials</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="center">
      <p class="eyebrow">What we make</p>
      <h2>Something for everyone</h2>
      <p class="lead">Sweet or dry wine, a cold pint, or a hard cider. Try a flight and find your favorite.</p>
    </div>
    <div class="grid four" style="margin-top:28px">
      <div class="card">{slot("HOME-CARD-FOOD")}<div class="body"><h3>Food</h3><p>Flatbreads, paninis, wraps, nachos and shareable platters. Served every day, open to close.</p><a class="more" href="menu.html">The menu</a></div></div>
      <div class="card">{slot("HOME-CARD-BEER")}<div class="body"><h3>Beer &amp; Cider</h3><p>12 taps that change with the seasons.</p><a class="more" href="beer-cider.html">On tap now</a></div></div>
      <div class="card">{slot("HOME-CARD-WINE")}<div class="body"><h3>Wine</h3><p>Sweet and dry wines made from Lake Erie grapes.</p><a class="more" href="wine.html">Our wines</a></div></div>
      <div class="card">{slot("HOME-CARD-MUSIC")}<div class="body"><h3>Live music</h3><p>Local bands on stage. See who's playing next.</p><a class="more" href="events.html">The schedule</a></div></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="center"><p class="eyebrow">Coming up</p><h2>Next on the calendar</h2></div>
    <div class="grid three" style="margin-top:20px">{next_events(3)}</div>
    <p class="center" style="margin-top:18px"><a class="btn outline" href="events.html">All events</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    {slot("HOME-MUGCLUB")}
    <div>
      <p class="eyebrow">Mug Club 2027</p>
      <h2>A free pour every Wednesday</h2>
      <p>$85 a year. A free 20 oz beer, cider or glass of wine every Wednesday, your own collectible glass, a members-only T-shirt and members-only nights.</p>
      <a class="btn gold" href="mug-club.html">Join the Mug Club</a>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="center"><p class="eyebrow">The barn</p><h2>Our 1800s cider barn</h2></div>
    <div class="grid three" style="margin-top:20px">{slot("HOME-INSIDE")}{slot("ABOUT-2012")}{slot("ABOUT-2014")}</div>
    <p class="center" style="margin-top:14px"><a class="more" href="about.html">Our story</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="center"><h2>On Instagram</h2><p class="lead"><a href="{IG}" target="_blank" rel="noopener">@arundelcellarsbrewing</a></p></div>
    <div class="grid six" style="margin-top:16px">{"".join(slot(f"HOME-IG-{i}") for i in range(1, 7))}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="cta">
      <h2>Take Arundel home</h2>
      <p>Order our wines online and ship to your door. Free shipping on 12 bottles or more. Gift cards make a great present.</p>
      <div class="btn-row">
        <a class="btn gold" href="{SHOP}" target="_blank" rel="noopener">Shop Wine Online</a>
        <a class="btn ghost" href="shop.html">Gift Cards &amp; Merch</a>
      </div>
    </div>
  </div>
</section>
<script>
(function(){{var h=["12pm – 5pm","11am – 6pm","11am – 6pm","11am – 8pm","11am – 6pm","11am – 9pm","11am – 9pm"];
var el=document.getElementById('today-hours');if(el)el.textContent=h[new Date().getDay()];}})();
</script>
"""

# ---------------------------------------------------------------- VISIT
def closures():
    if not CLOSED:
        return "None scheduled right now."
    return "<br>".join(f'{_d(r["date"]).strftime("%b")} {_d(r["date"]).day}: {esc(r.get("title") or "Closed")}' for r in CLOSED)

visit = f"""
<section class="section" style="padding-bottom:0"><div class="wrap">
  <p class="eyebrow">Hours &amp; directions</p><h1>Visit Us</h1><p class="lead">{ADDRESS}</p>
  <div class="btn-row"><a class="btn gold" href="{MAP_LINK}" target="_blank" rel="noopener">Get Directions</a><a class="btn outline" href="{PHONE_LINK}">Call {PHONE}</a></div>
</div></section>

<section class="section">
  <div class="wrap grid two" style="align-items:start">
    <div>
      <h2>Hours</h2>
      {hours_table()}
      <p style="margin-top:14px"><b>{FOOD_HOURS}</b></p>
      <p style="color:var(--muted)">Lunch specials Mon–Fri, 11am–3pm. See the <a href="events.html">events page</a> for live music.</p>
      <h3 style="margin-top:22px">Holiday closures</h3>
      <p style="color:var(--muted)">{closures()}</p>
    </div>
    <div>
      {slot("VISIT-EXTERIOR")}
      <h2 style="margin-top:20px">Find us</h2>
      <iframe class="map" src="{MAP_EMBED}" loading="lazy" title="Map to Arundel Cellars"></iframe>
      <p style="margin-top:12px"><b>{ADDRESS}</b><br>On Route 20 (East Main Road), east of the town of North East. About 20 minutes from Erie. {ph("check driving directions and parking info")}</p>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    {slot("VISIT-PATIO")}
    <div>
      <h2>Good to know</h2>
      <ul class="ticks">
        <li>No reservations needed. Groups of 10 or more, please call ahead.</li>
        <li>Gluten free crackers and bread on request. All our wines and hard ciders are gluten free.</li>
        <li>Leashed dogs welcome on our patios and outdoor areas.</li>
        <li>You must be 21+ to drink.</li>
      </ul>
    </div>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap" style="max-width:780px">
    <h2 class="center">Questions</h2>
    <details><summary>Do you take reservations?</summary><p>We don't take normal reservations. If you are bringing a group of 10 or more, please call us first at {PHONE}. This helps us have enough staff, and we can suggest a time that does not overlap with other large groups.</p></details>
    <details><summary>When is food served?</summary><p>{FOOD_HOURS} The lunch specials run Monday to Friday, 11am to 3pm, but you can order from the <a href="menu.html">full menu</a> any time we are open.</p></details>
    <details><summary>Do you have gluten free options?</summary><p>Yes. Our kitchen has gluten free crackers and bread on request. All of our wines and hard ciders are gluten free.</p></details>
    <details><summary>Are you dog friendly?</summary><p>We love dogs! Dogs must stay on a leash and stay outside, on one of our patios or in the open area behind the building.</p></details>
    <details><summary>Can I bring my kids?</summary><p>Yes. Kids are welcome with an adult. You must be 21+ to drink.</p></details>
    <details><summary>Can I buy wine to take home?</summary><p>Yes. Buy bottles at the bar, or <a href="{SHOP}" target="_blank" rel="noopener">order online</a> and we ship to you. Free shipping on 12 bottles or more.</p></details>
    <details><summary>Do you offer case discounts?</summary><p>Yes. In our tasting room or online, save 5% when you buy 6 or more bottles, and 10% when you buy 12 or more. Online, the discount comes off at checkout.</p></details>
    <details><summary>Do you sell gift cards?</summary><p>Yes. <a href="{GIFT}" target="_blank" rel="noopener">Buy gift cards online</a> or at the bar.</p></details>
    <details><summary>Can I host a party here?</summary><p>Yes. See <a href="private-events.html">Private Events &amp; Groups</a>.</p></details>
  </div>
</section>
"""

# ---------------------------------------------------------------- FOOD MENU
menu = f"""
{hero2("MENU-HERO", f'<h1>Food Menu</h1><p>{FOOD_HOURS}</p>', short=True)}

<section class="section">
  <div class="wrap">
    {menu_switch("menu.html")}
    {price_note}
    <div class="center"><p class="eyebrow">Monday – Friday, 11am – 3pm</p><h2>Lunch Specials</h2>
      <p class="cat-note">The full menu is available all day, too.</p></div>
    <div class="specials" style="margin:20px 0 40px">
      {specials_html()}
    </div>
    <div class="btn-row" style="justify-content:center;margin-bottom:40px"><a class="btn outline" href="#specials">See the {SPECIALS_LABEL}</a></div>

    <div class="menu-cols">
      {menu_sections(REGULAR_ROWS, "section", slots=SECTION_SLOTS)}
    </div>
    <p class="cat-note">{ph("DoorDash button (link from the live Menu page); 'Order for pickup' button only if Toast online ordering is turned on")}</p>
  </div>
</section>

<section class="section alt" id="specials">
  <div class="wrap">
    <div class="center"><p class="eyebrow">Right now</p><h2>{SPECIALS_LABEL}</h2>
      <p class="lead">Our seasonal menu changes a few times a year.</p></div>
    <div class="menu-cols" style="margin-top:28px">
      {menu_sections(SEASONAL_ROWS, "section") or f'<p>Ask your server, or call <a href="{PHONE_LINK}">{PHONE}</a>.</p>'}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2>Gluten free?</h2>
    <p><b>Gluten free bread and crackers are available.</b> Just ask when you order. *Gluten free crackers are $2 extra. All food is made in a kitchen that also handles gluten.</p>
    <div class="btn-row" style="margin-top:20px"><a class="btn" href="visit.html">Plan Your Visit</a><a class="btn outline" href="beer-cider.html">See Our Beer &amp; Cider</a></div>
  </div>
</section>
"""

# ---------------------------------------------------------------- BEER & CIDER
beercider = f"""
{hero2("BEER-HERO", '<h1>Beer &amp; Cider</h1><p>Brewed here. The taps change all the time.</p>', short=True)}

<section class="section" id="on-tap">
  <div class="wrap">
    {menu_switch("beer-cider.html")}
    <div class="center"><p class="eyebrow">Updated by our brew crew</p><h2>On tap now</h2>
      <p class="lead">Check in and rate our beers on <a href="{UNTAPPD}" target="_blank" rel="noopener">Untappd</a>.</p></div>
    <div class="menu-cols" style="margin-top:24px">
      <div class="menu-cat"><h2>Beer</h2>{tap_cards("beer")}</div>
      <div class="menu-cat"><h2>Cider</h2>{tap_cards("cider")}</div>
      {menu_sections([r for r in DRINK_ROWS if r["group"].lower() in ("beer", "cider")], "group")}
    </div>
  </div>
</section>

<section class="section alt" id="beer">
  <div class="wrap split flip">
    <div>
      <p class="eyebrow">Craft Beer</p>
      <h2>What's on tap?</h2>
      <p>We have a 12-tap draft system that changes with the seasons. There is always something for beer beginners, IPA lovers, and seasonal fans.</p>
      <ul class="ticks">
        <li><b>Flight:</b> four 6 oz pours of your choice {ph("price")}</li>
        <li><b>Pint:</b> 16 oz glass {ph("price")}</li>
        <li><b>To go:</b> 2 liter growler or 32 oz crowler can {ph("prices")}</li>
      </ul>
      <p>Coming for one special beer? Some are seasonal. Call first to check: <a href="{PHONE_LINK}">{PHONE}</a>.</p>
    </div>
    {slot("BEER-FLIGHT")}
  </div>
  <div class="wrap split" style="margin-top:40px">
    {slot("BEER-GROWLER")}
    <div>
      <p class="eyebrow">To go</p>
      <h2>Growlers &amp; crowlers</h2>
      <p>Take a favorite home. We fill a 2 liter growler or a 32 oz crowler can from any tap. Ask your bartender.</p>
    </div>
  </div>
</section>

<section class="section" id="cider">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Hard Cider</p>
      <h2>Same apples, new kick</h2>
      <p>For many years our barn was a cider mill, pressing sweet apple cider for the neighborhood. We kept the apples and added a little kick. Our hard ciders are gluten free.</p>
      <p>Fan favorite: <b>Caramel Apple</b> hard cider (seasonal). See what's pouring now in the tap list above.</p>
      <p><a class="btn outline" href="{UNTAPPD}" target="_blank" rel="noopener">Arundel on Untappd</a></p>
    </div>
    {slot("BEER-CIDER")}
  </div>
</section>
"""

# ---------------------------------------------------------------- WINE
def _stores_attr():
    """Store list (data/stores.json, made by _source/stores.py) inlined for the Wine page finder."""
    f = DATA / "stores.json"
    rows = _json.loads(f.read_text(encoding="utf-8")) if f.exists() else []
    slim = [{"n": r["name"], "a": r["address"], "la": r.get("lat"), "ln": r.get("lng")} for r in rows]
    return _html.escape(_json.dumps(slim, ensure_ascii=False, separators=(",", ":")), quote=True)

STORES_JSON = _stores_attr()
STORE_COUNT = len(_json.loads((DATA / "stores.json").read_text(encoding="utf-8"))) if (DATA / "stores.json").exists() else 0


SIZE_RE = _re.compile(r"\s*[-\u2013]?\s*(750\s?ml|1\.5\s?l)\s*$", _re.I)
FILTERS = [("all", "All"), ("red", "Red"), ("white", "White"), ("rose-fruit", "Ros\u00e9 &amp; Fruit"), ("dessert-gift", "Dessert &amp; Gift")]
MERGED_TWINS = []   # names merged into one card (printed by the build)
# Owner ruling 12/21: both "Reunion" items are the same wine, a ros\u00e9. Our side only; Vinoshipper data is not changed.
TYPE_OVERRIDE = {12242: "Ros\u00e9"}


def _group(p):
    t = p.get("type") or p.get("category") or ""
    return {"Red": "red", "White": "white", "Ros\u00e9": "rose-fruit", "Fruit": "rose-fruit",
            "Fortified Wine": "dessert-gift", "Multi-Pack": "dessert-gift"}.get(t, "dessert-gift")


def _size_label(p):
    z = (p.get("size") or "")
    if z.startswith("750"): return "750 ml"
    if z.startswith("1.5"): return "1.5 L"
    return z.replace(" Bottle", "")


def _price(x):
    return f'${x:,.2f}'.replace(".00", "")


def wine_shop():
    """'Shop our wines' cards from data/vino_products.json (Vinoshipper's public product feed). Add to cart + cart come from the Vinoshipper Injector; checkout is on Vinoshipper.
    Size twins (same name once the size suffix is removed, same type, different size) become ONE card with a size switch."""
    f = DATA / "vino_products.json"
    if not f.exists():
        return ""
    d = _json.loads(f.read_text(encoding="utf-8"))
    groups = {}
    order = []
    for p in d["products"]:
        p = dict(p)
        if p["id"] in TYPE_OVERRIDE:
            p["type"] = TYPE_OVERRIDE[p["id"]]
        key = (SIZE_RE.sub("", p["name"]).strip().lower(), p.get("type"))
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append(p)
    cards_data = []
    for key in order:
        vs = groups[key]
        if len(vs) > 1 and len({_size_label(v) for v in vs}) == len(vs):
            vs.sort(key=lambda v: 0 if _size_label(v) == "750 ml" else 1)
            MERGED_TWINS.append(SIZE_RE.sub("", vs[0]["name"]).strip() + " (" + " / ".join(_size_label(v) for v in vs) + ")")
            cards_data.append(vs)
        else:
            for v in vs:
                cards_data.append([v])
    cards_data.sort(key=lambda vs: (not any(v["in_stock"] for v in vs),))  # stable: in stock first
    cards = []
    counts = {k: 0 for k, _ in FILTERS}
    for vs in cards_data:
        p = next((v for v in vs if v["in_stock"]), vs[0])
        multi = len(vs) > 1
        name = SIZE_RE.sub("", p["name"]).strip() if multi else p["name"]
        grp = _group(p)
        counts["all"] += 1
        counts[grp] += 1
        paras = [_html.unescape(x).strip() for x in p["desc"].split("\n") if x.strip() and x.strip().lower() != "unlock the experience!"]
        thin = len(p["desc"]) < 150
        long_ = len(" ".join(paras)) > 110
        tags = [t for t in (p.get("type") if p.get("type") not in (None, "None") else None, p.get("varietal") if p.get("varietal") not in (None, "None", p.get("type")) else None) if t]
        abv = [f'{p["abv"]:g}% ABV'] if p.get("abv") else []
        meta = " &middot; ".join(_html.escape(x) for x in tags + abv + ([] if multi or not p.get("size") else [_size_label(p)]))
        sw = ""
        buys = []
        for v in vs:
            units = "Packs" if v["pack"] else "Bottles"
            if v["in_stock"]:
                buy = f'<div class="vs-add-to-cart vs-horizontal" data-vs-product-id="{v["id"]}" data-vs-product-units="{units}"></div>'
            else:
                buy = '<p class="wc-out">Sold out online. Ask us at the bar.</p>'
            buys.append(f'<div class="wc-variant{"" if v is p else " is-off"}" data-size="{_size_label(v)}" data-vid="{v["id"]}"><span class="wc-price">{_price(v["price"])}</span>{buy}</div>')
        if multi:
            btns = "".join(f'<button type="button" class="wc-sz" aria-pressed="{"true" if v is p else "false"}" data-vid="{v["id"]}">{_size_label(v)}</button>' for v in vs)
            sw = f'<div class="wc-sizes" role="group" aria-label="Bottle size for {_html.escape(name)}" hidden>{btns}</div>'
        more = '<button type="button" class="wc-morebtn" aria-expanded="false" hidden>More about this wine</button>' if long_ else ""
        sold = not any(v["in_stock"] for v in vs)
        cards.append(f"""<article class="wine-card{' sold' if sold else ''}" data-group="{grp}">
  <div class="wc-img"><img src="{_html.escape(p["img"])}" alt="{_html.escape(name)} bottle" loading="lazy"></div>
  <div class="wc-body">
    <p class="wc-meta">{meta}</p>
    <h3>{_html.escape(name)}</h3>
    <div class="wc-desc{' clamp' if long_ else ''}">{"".join("<p>" + _html.escape(x) + "</p>" for x in paras)}</div>
    {more}
    {ph("nicer description to write") if thin else ""}
    {sw}
    <div class="wc-buy">{"".join(buys)}</div>
  </div>
</article>""")
    print("filter counts:", counts)
    chips = "".join(f'<button type="button" class="wc-chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{lab}</button>' for k, lab in FILTERS)
    return f"""
<section class="section" id="shop-wines">
  <div class="wrap">
    <div class="center"><p class="eyebrow">Order online</p><h2>Shop Our Wines</h2>
    <p class="lead">Add bottles to your cart here. Checkout is on Vinoshipper, our secure wine shop.<br><b>Free shipping on 12 bottles or more.</b><br>Save 5% on 6 or more bottles and 10% on 12 or more, in our tasting room or online at checkout.</p></div>
    <div class="wc-filters" id="wc-filters" role="group" aria-label="Filter wines by type" hidden>{chips}</div>
    <p class="wc-status" id="wc-status" role="status" aria-live="polite"></p>
    <div class="wine-grid" id="wine-grid">{"".join(cards)}</div>
    <p class="shop-fail" id="shop-fail" hidden>Our online cart did not load. You can still <a href="{SHOP}" target="_blank" rel="noopener">shop all our wines on Vinoshipper</a>.</p>
    <p class="center shop-fallback">Prefer to browse there? <a href="{SHOP}" target="_blank" rel="noopener">See the full shop on Vinoshipper</a>. We ship to many states; Vinoshipper checks yours at checkout.</p>
    <div class="note" style="margin-top:16px"><strong>Draft note:</strong> Names, prices, photos and descriptions are Vinoshipper's own, pulled {d["pulled"]} (data/vino_products.json). Size twins (750 ml and 1.5 L) share one card; both Reunion items are shown as one ros&eacute; (our typing only). Yellow boxes mark thin descriptions to rewrite. Add to cart needs the Vinoshipper Injector to be allowed on this web address in the Vinoshipper account (Account, Integration - Injector).</div>
  </div>
</section>
<script>
window.document.addEventListener('vinoshipper:loaded', function () {{
  window.Vinoshipper.init(755, {{ cartPosition: 'end', skipAnalytics: true }});
}}, false);
(function () {{
  var f = document.getElementById('shop-fail');
  function bad() {{ if (f) f.hidden = false; }}
  var s = document.createElement('script');
  s.src = 'https://vinoshipper.com/injector/index.js'; s.onerror = bad; document.body.appendChild(s);
  setTimeout(function () {{ if (!window.Vinoshipper) bad(); }}, 8000);
}})();
</script>
"""


wine = f"""
{hero2("WINE-HERO", '<p class="eyebrow" style="color:#f3d9a4">Grown and made in North East, PA</p><h1>Our Wines</h1><p>Sweet to dry, there is a bottle here for every taste.</p><div class="btn-row"><a class="btn gold" href="#shop-wines">Shop wines</a><a class="btn outline light" href="#where-to-buy">Find a store</a></div>', short=True)}

<section class="section wine-intro" id="wine">
  <div class="wrap">
    <div class="wi-points">
      <div><h3>Grown by Lake Erie</h3><p>Warm falls give our grapes extra time to ripen. Sandy soil adds flavor.</p></div>
      <div><h3>Sweet to dry</h3><p>From Sweet Kiss to Merlot and Cabernet Sauvignon, find the wine you love.</p></div>
      <div><h3>Taste it first</h3><p>Try a flight at the bar and pick your favorite. <span class="wi-ph">{ph("flight prices")}</span></p></div>
    </div>
    <p class="wi-bar"><span>At the bar only</span> New on the shelf: <b>Grüner Veltliner</b>. Rosé fans, try <b>Double Play Rosé</b>.</p>
  </div>
</section>
{wine_shop()}
<section class="section alt" id="where-to-buy">
  <div class="wrap">
    <div class="center"><p class="eyebrow">Near you</p><h2>Find Arundel wine near me</h2><p class="lead">Tap the button and we will list the closest stores that carry our wine. Your location stays in your browser. We never see it or save it.</p></div>
    <div class="finder" id="finder" data-stores="{STORES_JSON}">
      <div class="finder-top center">
        <button type="button" class="btn gold finder-go" id="finder-go">Use my location</button>
        <p class="finder-msg" id="finder-msg" role="status" aria-live="polite"></p>
      </div>
      <div class="finder-search">
        <label for="finder-q">Or search by town or ZIP</label>
        <input type="search" id="finder-q" placeholder="Erie, Meadville, 16509 ..." autocomplete="off">
      </div>
      <div id="finder-list" class="finder-list" aria-live="polite"></div>
      <p class="center" style="margin-top:16px"><button type="button" class="btn outline" id="finder-more" hidden>Show all stores</button></p>
      <details class="finder-all"><summary>See all {STORE_COUNT} stores</summary><div id="finder-all-list" class="finder-list"></div></details>
      <noscript><p class="center">Turn on JavaScript to use the store finder, or see the map below.</p></noscript>
    </div>
    <details class="finder-map">
      <summary>See them all on a map</summary>
      <iframe class="map" src="{RETAIL_MAP}" loading="lazy" title="Stores that sell Arundel wine"></iframe>
    </details>
  </div>
</section>
"""

# ---------------------------------------------------------------- EVENTS & MUSIC
events = f"""
{hero2("EVENTS-HERO", '''<h1>Events &amp; Live Music</h1><p>Live music every Friday night and Sunday afternoon.</p>
  <div class="btn-row"><a class="btn gold" href="#music">The Music Schedule</a><a class="btn ghost" href="#big-events">Big Events</a></div>''', short=True)}

<section class="section" id="music">
  <div class="wrap">
    <div class="center"><p class="eyebrow">Indoors · Winter 2026–27</p><h2>Live Music Schedule</h2><p class="lead">Come for a glass, stay for the band.</p></div>
    <div class="grid two" style="margin-top:24px">
      <div class="sched">{slot("EVENTS-SUNDAY")}<h3 style="margin-top:14px">Sunday Afternoon Music <small>1pm – 4pm</small></h3><ul>{sched(SUN)}</ul></div>
      <div class="sched">{slot("EVENTS-FRIDAY")}<h3 style="margin-top:14px">Friday Night Music <small>6pm – 9pm</small></h3><ul>{sched(FRI)}</ul></div>
    </div>
    <p class="center" style="color:var(--muted);font-size:.9rem;margin-top:16px">Schedule updated {TODAY.strftime("%B")} {TODAY.day}, {TODAY.year}. Bands can change; call {PHONE} to check.</p>
  </div>
</section>

<section class="section alt" id="big-events">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Big events</p>
      <h2>Blossom Festival and Saturday events</h2>
      <p>Our yearly Grape Blossom Festival is in the vineyard each June. We are adding more Saturday events. Watch this page and our Facebook for dates.</p>
      <ul class="ticks">
        <li>{ph("event name, date and time")}</li>
        <li>{ph("event name, date and time")}</li>
      </ul>
      <a class="btn" href="{NEWS}" target="_blank" rel="noopener">Get Event News by Email</a>
    </div>
    {slot("EVENTS-BLOSSOM")}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="center"><h2>Coming Up</h2></div>
    <div class="grid two" style="margin-top:24px">
      {event_cards()}
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap center">
    <h2>Plan a party with us</h2>
    <p class="lead">Birthdays, showers, work parties and more. Groups of 10+ please call ahead.</p>
    <div class="btn-row"><a class="btn" href="private-events.html">Private Events</a><a class="btn outline" href="{PHONE_LINK}">Call {PHONE}</a></div>
  </div>
</section>
"""

# ---------------------------------------------------------------- MUG CLUB (text copied from the live 2027 page, arundelcellars.com/mug-club.html, 12/21)
MUG_JOIN = "https://www.toasttab.com/subscription/c8f68c9d-6e40-4c84-a94e-f884eb993e47"
def _perk(ico, h, t):
    return f'<div class="perk"><div class="icon">{ICON[ico]}</div><h3>{h}</h3><p>{t}</p></div>'
mugclub = f"""
{hero2("MUG-HERO", f'<p class="eyebrow" style="color:#fff">Join the</p><h1>Mug Club 2027</h1><p>A free 20 oz beer, cider or glass of wine every Wednesday, your own collectible glass, and members-only nights. Sign up from your phone in two minutes.</p><div class="btn-row"><a class="btn gold" href="{MUG_JOIN}" target="_blank" rel="noopener">Join now · $85 a year</a><a class="btn outline light" href="#perks">See the perks</a></div>', short=True)}

<section class="section" id="perks">
  <div class="wrap">
    <div class="center"><p class="eyebrow">$85 a year</p><h2>What members get</h2></div>
    <div class="grid three" style="margin-top:24px">
      {_perk("mug", "Free pour every Wednesday", "A 20 oz beer, a 20 oz cider or a glass of wine, on us, every Wednesday all year.")}
      {_perk("gift", "Welcome drink on us", "Sign up and your first drink is free: any beer, wine or cider you like, poured in your new glass.")}
      {_perk("star", "Collectible Mug Club glass", "Your own Arundel Mug Club glass. We keep it at the bar for you all year, and it's yours to take home at the end of the year.")}
      {_perk("tag", "Members-only T-shirt", "A Mug Club exclusive Arundel T-shirt.")}
      {_perk("mug", "20 oz for the price of 16", "Any day you visit, your beer or cider comes in the bigger pour.")}
      {_perk("ticket", "Half-price appetizers", "The first Wednesday of every month.")}
      {_perk("party", "Two Member Appreciation Nights", "Wednesday parties just for members: June 2027 and January 2028.")}
      {_perk("flight", "Bring a friend", "Four guest tasting flights a year, on us. Just tell your bartender; we keep count.")}
    </div>
    <div class="grid two" style="margin-top:28px">{slot("MUG-GLASS")}{slot("MUG-SHIRT")}</div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split flip">
    {slot("MUG-MEMBERS")}
    <div>
      <p class="eyebrow">Wednesdays</p>
      <h2>Wednesday is Mug Club night!</h2>
      <p>Bring a friend. Beer, cider or wine, your Wednesday pour is on us.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="center"><h2>How it works</h2></div>
    <div class="grid three steps" style="margin-top:20px">
      <div class="step"><h3>Join online</h3><p>Tap Join and pay by card on our secure Toast sign-up page. Use your cell number.</p></div>
      <div class="step"><h3>Come see us</h3><p>Next visit, give the bartender your phone number. You'll show as a Mug Club member. Your T-shirt is waiting, your first drink is on us, and your glass stays on our Mug Club shelf, ready for every visit.</p></div>
      <div class="step"><h3>Come in Wednesdays</h3><p>Give your phone number at the bar and your free pour is ready. Cheers!</p></div>
    </div>
  </div>
</section>

<section class="section alt" id="join">
  <div class="wrap center">
    <p class="eyebrow">Join the 2027 Mug Club</p>
    <h2>$85</h2>
    <p class="lead">Membership runs March 1, 2027 – February 29, 2028. One payment for the year.</p>
    <div class="btn-row" style="justify-content:center"><a class="btn gold" href="{MUG_JOIN}" target="_blank" rel="noopener">Join now – pay online</a></div>
    <div class="note" style="max-width:640px;margin:20px auto 0"><b>2026 members: thank you!</b> Your membership now runs through February 28, 2027 – two extra months on us. Renew here any time before March 1.</div>
  </div>
</section>

<section class="section">
  <div class="wrap" style="max-width:760px">
    <div class="center"><h2>Questions</h2></div>
    <details><summary>Can I get wine or cider instead of beer?</summary><p>Yes. Your Wednesday pour can be a 20 oz beer, a 20 oz cider or a glass of wine.</p></details>
    <details><summary>How does the bartender know I'm a member?</summary><p>Give your phone number at the bar. Your Mug Club tag shows on your guest profile at the register.</p></details>
    <details><summary>When do I renew?</summary><p>Once a year, by March 1, with one payment. It does not renew on its own.</p></details>
    <details><summary>Can I give it as a gift?</summary><p>Yes. Call us at <a href="{PHONE_LINK}">{PHONE}</a> or stop by the bar. We sign up the person you are gifting it to with their name, phone and email, and you pay. Their T-shirt, glass and welcome drink wait for them at the bar.</p></details>
    <details><summary>Questions?</summary><p>Call <a href="{PHONE_LINK}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></details>
  </div>
</section>
"""

# ---------------------------------------------------------------- PRIVATE EVENTS & GROUPS
CONTACT_BLOCK = f"""<h2>Get in touch</h2>
      <p><b>Phone:</b> <a href="{PHONE_LINK}">{PHONE}</a><br><b>Email:</b> <a href="mailto:{EMAIL}">{EMAIL}</a><br><b>Address:</b> {ADDRESS}</p>
      <p><a href="{FB}" target="_blank" rel="noopener">Facebook</a> · <a href="{IG}" target="_blank" rel="noopener">Instagram</a></p>
      <p><a class="btn outline" href="{NEWS}" target="_blank" rel="noopener">Sign Up for Our Newsletter</a></p>"""

private = f"""
{hero2("PRIV-HERO", '<h1>Private Events &amp; Groups</h1><p>Birthdays, showers, rehearsal dinners, work parties and more.</p>', short=True)}

<section class="section" id="private-events">
  <div class="wrap grid two" style="align-items:start">
    <div>
      <p class="eyebrow">Host your party at Arundel</p>
      <h2>What's included</h2>
      <ul class="ticks">
        <li>Space: {ph("rooms or areas you can book")}</li>
        <li>Group size: {ph("max guests")}</li>
        <li>Food and drink packages: {ph("options and prices")}</li>
        <li>Booking fee or minimum: {ph("details")}</li>
      </ul>
      <p>Groups of 10 or more, please call ahead, even if you just want a table. To ask about a date, call <a href="{PHONE_LINK}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </div>
    {slot("PRIV-PARTY")}
  </div>
  <div class="wrap" style="margin-top:36px">
    <h3>Our spaces</h3>
    <div class="grid two">{slot("PRIV-SPACE-1")}{slot("PRIV-SPACE-2")}</div>
  </div>
</section>

<section class="section alt" id="contact">
  <div class="wrap grid two" style="align-items:start">
    <div>
      {CONTACT_BLOCK}
    </div>
    <div>
      <div class="note"><strong>Draft note:</strong> This form does not send yet. It needs a form service (the website builder's own form, or a free tool like Formspree) when the site goes live.</div>
      <form onsubmit="alert('Draft only – this form does not send yet.');return false;">
        <div class="field"><label for="n">Name</label><input id="n" required></div>
        <div class="field"><label for="e">Email</label><input id="e" type="email" required></div>
        <div class="field"><label for="t">Topic</label><select id="t"><option>Private event</option><option>General question</option><option>Mug Club</option><option>Job</option></select></div>
        <div class="field"><label for="m">Message</label><textarea id="m" required></textarea></div>
        <button class="btn" type="submit">Send</button>
      </form>
    </div>
  </div>
</section>
"""

# ---------------------------------------------------------------- ABOUT
about = f"""
<section class="section" style="padding-bottom:0"><div class="wrap"><p class="eyebrow">Our story</p><h1>A family winery in a restored 1800s cider barn</h1></div></section>

<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Our building</p>
      <h2>Why "Arundel"?</h2>
      <p>Our barn was built in the late 1800s and was a cider mill for many years.</p>
      <p>In 1921, Frank Shultz bought the barn, the apple orchards and the vineyards. He had just come home from World War I. In England he had seen a beautiful castle called <b>Arundel</b>. He painted it on the side of his barn, with his business name, Shultz Farm. The cider mill pressed sweet apple cider for the neighborhood for many years.</p>
      <p>In 2012 our family bought the farm. Like "Grandpa Shultz," we loved the castle. This barn was our castle too, so we named our business Arundel Cellars &amp; Brewing Co.</p>
    </div>
    <div class="grid two">
      <div>{slot("ABOUT-2012")}<p class="cat-note" style="margin-top:6px">The barn in 2012</p></div>
      <div>{slot("ABOUT-2014")}<p class="cat-note" style="margin-top:6px">After the remodel, 2014</p></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="center"><p class="eyebrow">The remodel</p><h2>Bringing the barn back</h2></div>
    <p class="lead center" style="max-width:700px;margin:0 auto">We started restoring the orchards and vineyards in May 2012. Work on the barn started in December 2012. We opened our doors in 2014, and we celebrated 10 years in 2024. {ph("remodel photos from the old 'The Remodel' page, which is empty today")}</p>
  </div>
</section>

<section class="section">
  <div class="wrap split flip">
    {slot("ABOUT-PARTNERS")}
    <div>
      <p class="eyebrow">Our people</p>
      <h2>Four families, one dream team</h2>
      <p>Arundel is run by four families with a long history in wine and grape growing. Together we have over 100 years of experience.</p>
      <p>Our goal is simple: make great wine, beer and cider, keep the room warm and welcoming, and make every guest feel at home.</p>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    {slot("ABOUT-BREWER")}
    <div>
      <p class="eyebrow">How it's made</p>
      <h2>Wine, beer and cider, all made here</h2>
      <p>Everything we pour starts right here. Our grapes are picked and pressed each fall for our wines. Our beer is brewed in our own brewhouse, and our hard ciders start with local apples.</p>
      <p>From vine to glass, grain to pint, and orchard to cider, it is all made at the barn. {ph("a line or two from the winemaker and brewer")}</p>
    </div>
  </div>
  <div class="wrap" style="margin-top:2rem">
    <div class="grid three">
      <figure class="made">{slot("MADE-WINE")}<figcaption><b>Wine</b> Fresh wine on its way to our bottling line.</figcaption></figure>
      <figure class="made">{slot("MADE-BEER")}<figcaption><b>Beer</b> Keg day: checking every batch before it goes on tap.</figcaption></figure>
      <figure class="made">{slot("MADE-CIDER")}<figcaption><b>Cider</b> Apples on their way to the press.</figcaption></figure>
    </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split flip">
    {slot("ABOUT-VINEYARD")}
    <div>
      <p class="eyebrow">Our place</p>
      <h2>Lake Erie Wine Country</h2>
      <p>We are in the largest grape growing area east of the Rocky Mountains. Lake Erie keeps our falls warm, so our grapes have more time to ripen. Our sandy soil adds flavor and drains well.</p>
      <p>We are proud members of <a href="http://www.lakeeriewinecountry.org/" target="_blank" rel="noopener">Lake Erie Wine Country</a>, which promotes the wineries along the south shore of Lake Erie.</p>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <h2 class="center">In the news</h2>
    <div class="grid two" style="margin-top:20px">
      <div class="card"><div class="body"><p class="eyebrow">Ballpark Digest · 2019</p><h3>SeaWolves partner with Arundel Cellars</h3><p>Our wine partnership with the Erie SeaWolves.</p>
        <a class="more" href="https://ballparkdigest.com/2019/04/26/seawolves-partner-with-arundel-cellars-brewing-company-on-wine-initiatives/" target="_blank" rel="noopener">Read the story</a></div></div>
      <div class="card"><div class="body"><p class="eyebrow">YourErie</p><h3>Arundel Cellars team up with the Erie SeaWolves</h3><p>TV news story about the partnership.</p>
        <a class="more" href="https://www.yourerie.com/sports/arundel-cellars-team-up-with-the-erie-seawolves/1955612511" target="_blank" rel="noopener">Read the story</a></div></div>
    </div>
  </div>
</section>
"""

# ---------------------------------------------------------------- SHOP
shop = f"""
<section class="section" style="padding-bottom:0"><div class="wrap"><p class="eyebrow">Take Arundel home</p><h1>Shop</h1></div></section>

<section class="section">
  <div class="wrap split">
    {slot("SHOP-GIFTCARD")}
    <div>
      <h2>Gift cards</h2>
      <p>Give a night out at Arundel. Buy online and send it by email, or pick one up at the bar.</p>
      <a class="btn gold" href="{GIFT}" target="_blank" rel="noopener">Buy a Gift Card</a>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="center"><h2>Merch</h2><p class="lead">Arundel merch. {ph("Shopify buy buttons go here; the live Merch page needs a script that shows nothing without it")}</p></div>
    <div class="grid three" style="margin-top:20px">{slot("SHOP-ITEM-1")}{slot("SHOP-ITEM-2")}{slot("SHOP-ITEM-3")}</div>
  </div>
</section>

<section class="section">
  <div class="wrap center">
    <h2>Wine, shipped to you</h2>
    <p class="lead">Free shipping on 12 bottles or more. See what we make on the <a href="wine.html">Wine page</a>.</p>
    <div class="btn-row"><a class="btn" href="{SHOP}" target="_blank" rel="noopener">Shop Wine Online</a></div>
  </div>
</section>
"""

# ---------------------------------------------------------------- JOBS
jobs = f"""
<section class="section">
  <div class="wrap split">
    {slot("JOBS-TEAM")}
    <div>
      <p class="eyebrow">Jobs</p>
      <h1>Work with us</h1>
      <p>We are hiring part-time <b>bar and kitchen staff</b>. {ph("confirm open jobs")}</p>
      <ul class="ticks">
        <li>You love hospitality and helping guests</li>
        <li>You are on time, friendly and hard-working</li>
        <li>You have bar or restaurant experience</li>
        <li>You enjoy great wine and beer</li>
      </ul>
      <p>To apply, email your resume or application to <a href="mailto:{EMAIL}">{EMAIL}</a>, or bring it to the winery. {ph("link the Employment Application .docx from the current site")}</p>
    </div>
  </div>
</section>
"""

# ---------------------------------------------------------------- CREDITS
credits = f"""
<section class="section">
  <div class="wrap" style="max-width:900px">
    <h1>Photo Credits</h1>
    <p>All photos on this draft are Arundel's own:</p>
    <ul class="ticks">
      <li><b>Arundel's Facebook and Instagram</b> (@arundelcellarsbrewing): food, drinks, the barn, the patio and the vineyard, 2020 to 2025.</li>
      <li><b>Wine bottle photos</b>: Arundel product shots from 2022.</li>
      <li><b>2012 and 2014 barn photos</b>: from the current website (used only in "Our Story").</li>
      <li><b>Matt Kleck / LEWC photos</b> (photographer hired by Arundel, used with permission): the inside-the-barn photo (home page and private events) and the group photo on Our Story.</li>
      <li><b>Arundel's own archive</b>: the vineyard rows photo on the wine page.</li>
    </ul>
    <div class="note"><strong>Draft note:</strong> Gray boxes are photos we still need or are still checking. Social photos are sized for phones, so a few look soft on big screens; the live site should use new, larger shots. {ph("confirm none of these photos were taken by customers or other photographers")}</div>
  </div>
</section>
"""

PAGES = [
    ("index.html", "Arundel Cellars & Brewing Co. | Winery & Brewery in North East, PA",
     "Winery, brewery and cidery in a restored barn in North East, PA. Food, live music and Mug Club.", home),
    ("visit.html", "Visit Us: Hours & Directions | Arundel Cellars & Brewing Co.", "Hours, map, directions and FAQs for Arundel Cellars in North East, PA.", visit),
    ("menu.html", "Food Menu | Arundel Cellars & Brewing Co.", "Shareables, sandwiches, wraps, flatbreads and weekday lunch specials.", menu),
    ("beer-cider.html", "Beer & Cider On Tap | Arundel Cellars & Brewing Co.", "What's on tap now: our craft beers and hard ciders, updated by the brew crew.", beercider),
    ("wine.html", "Our Wines | Arundel Cellars & Brewing Co.", "Our sweet and dry wines, and where to buy them.", wine),
    ("events.html", "Events & Live Music | Arundel Cellars & Brewing Co.", "Live music every Friday 6-9pm and Sunday 1-4pm, Saturday events, and festivals.", events),
    ("mug-club.html", "Mug Club | Arundel Cellars & Brewing Co.", "Mug Club 2027: $85 a year. A free 20 oz beer, cider or glass of wine every Wednesday, your own collectible glass, a T-shirt and members-only nights.", mugclub),
    ("private-events.html", "Private Events & Groups | Arundel Cellars & Brewing Co.", "Host a party at Arundel, or get in touch with us.", private),
    ("about.html", "Our Story | Arundel Cellars & Brewing Co.", "The story of the Arundel barn, our families, and Lake Erie Wine Country.", about),
    ("shop.html", "Shop: Gift Cards, Merch & Wine | Arundel Cellars & Brewing Co.", "Gift cards, merch and wine shipped to your door.", shop),
    ("jobs.html", "Jobs | Arundel Cellars & Brewing Co.", "Join the Arundel team: bar and kitchen jobs.", jobs),
    ("privacy.html", "Privacy & Text Terms | Arundel Cellars & Brewing Co.", "Text message terms and privacy.", privacy),
    ("credits.html", "Photo Credits | Arundel Cellars & Brewing Co.", "Photo credits for the draft site.", credits),
    ("wine-club.html", "Wine Club | Arundel Cellars & Brewing Co.", "Join the Arundel Wine Club: Sweet or Dry, 4 bottles 4 times a year, member perks.", wineclub),  # on hold: not in the menu until the board approves
]

if __name__ == "__main__":
    for fname, title, desc, body in PAGES:
        (OUT / fname).write_text(page(fname, title, desc, body), encoding="utf-8")
        print("wrote", fname)
    real = sorted(k for k, v in SLOT_USED.items() if v == "photo")
    gray = sorted(k for k, v in SLOT_USED.items() if v == "placeholder")
    print("merged size twins:", MERGED_TWINS)
    print(f"photo slots: {len(SLOT_USED)} total, {len(real)} real photo, {len(gray)} placeholder")
    print("placeholders:", ", ".join(gray))
