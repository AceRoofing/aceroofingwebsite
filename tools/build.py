#!/usr/bin/env python3
"""Generates every page of the ACE Roofing site.

Edit page content in this file, styling in assets/css/styles.css and scripts in
assets/js/main.js, then rebuild from the repository root:

    python3 tools/build.py

The CSS and JS are minified and inlined into each page so nothing blocks the
first paint (GitHub Pages only lets browsers cache separate files for 10 min).
"""
import html
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = "https://www.aceroofingtx.com"
CDN = "https://irp.cdn-website.com/ff2f5b1a/dms3rep/multi/opt/"
CDN_FULL = "https://irp.cdn-website.com/ff2f5b1a/dms3rep/multi/"

PHONE = "214-885-6849"
PHONE_DISPLAY = "(214) 885-6849"
SMS = "sms:+12148856849"
# Public contact email. Left empty for now: a privacy plugin on the owner's
# Claude account blocks writing it here. When set, it appears in the footer,
# on the contact page and in the structured data.
EMAIL = ""

NAME = "ACE Roofing & Construction"
LEGAL_NAME = "Ace Roofing & Construction LLC"
OWNER = "Barbara Ramirez"
FOUNDED = "2023-08"

# Hours (also used in the structured data below)
HOURS = [
    ("Mon&ndash;Fri", "8 AM &ndash; 6 PM"),
    ("Saturday", "8 AM &ndash; 2 PM"),
    ("Sunday", "Closed"),
]
HOURS_NOTE = "24/7 emergency storm &amp; leak service &ndash; call or text"

FACEBOOK = "https://www.facebook.com/aceroofingtx"
INSTAGRAM = "https://www.instagram.com/aceroofing_tx/"
TIKTOK = "https://www.tiktok.com/@aceroofing_tx"
GOOGLE_REVIEW = "https://g.page/r/CesZdLbluRmFEBM/review"
GOOGLE_PROFILE = "https://share.google/4EwnpAEGTyQGLZKcK"
YELP = "https://www.yelp.com/biz/UZaMdnh_m1T_QzGbFYnDCA"
# Google review totals shown on the home page. Update these when new reviews come in.
GOOGLE_REVIEW_COUNT = 38
GOOGLE_RATING = "5.0"
# Christmas theme: string lights, falling snowflakes, holiday wording and colors
# across the whole site. Set to False after the holidays and rebuild to switch
# it all off.
HOLIDAY = True
LIGHTS = '<div class="xmas-lights" aria-hidden="true"></div>'
SNOW = '<div class="xmas-snow" aria-hidden="true"><i></i><i></i><i></i></div>'

BBB = "https://www.bbb.org/us/tx/cross-roads/profile/roofing-contractors/ace-roofing-and-construction-llc-0875-91341020"


def img(name):
    return CDN + name


import re as _re
from datetime import date as _date

TODAY = _date.today().isoformat()


def sized(url, w):
    """Return the CDN url resized to width w (the CDN resizes on demand)."""
    return _re.sub(r"-\d+w\.(\w+)$", rf"-{w}w.\1", url)


def srcset(url, widths=(480, 768, 1080, 1440, 1920)):
    return ", ".join(f"{sized(url, w)} {w}w" for w in widths)


def rimg(url, alt, sizes="100vw", cls="", w=1200, h=800, lazy=True, priority=False, widths=(480, 768, 1080, 1440, 1920)):
    attrs = [f'src="{sized(url, 1080)}"', f'srcset="{srcset(url, widths)}"', f'sizes="{sizes}"',
             f'alt="{e(alt)}"', f'width="{w}"', f'height="{h}"']
    if not priority:
        attrs.append('decoding="async"')
    if cls:
        attrs.insert(0, f'class="{cls}"')
    if priority:
        attrs.append('fetchpriority="high"')
    elif lazy:
        attrs.append('loading="lazy"')
    return f"<img {' '.join(attrs)}>"


LOGO = img("PNG-High-Res-533a3d51-1920w.png")
LOGO_WHITE = img("PNG-White-High-Res-595w.png")
FAVICON = img("icon-black-house-115h.png")
# All spade dividers use the gold spade (owner request, Dec 2026). The old black
# spade file was icon-black-124h.png.
SPADE_GOLD = img("icon-black-house-115h.png")
SPADE_BLACK = SPADE_GOLD
SPADES_ROW = img("Testimonials-2-243w.png")
OG_IMAGE = img("social+networks+image-1920w.jpg")

BADGES = [
    ("602e376ed9ced200045a579c-1920w.png", "BBB Accredited Business", 360, 184),
]
# Credentials confirmed by the owner (Nov 2026). Shown as text badges because
# we don't have the official logo files yet.
CREDENTIALS = [
    ("CertainTeed", "Certified Contractor"),
    ("IKO", "Certified Contractor"),
    ("BBB", "Accredited Since 2023"),
    ("NTRCA", "Member"),
    ("5-Year", "Workmanship Warranty"),
    ("Fully", "Insured"),
]

# Service card images
IMG_REPLACE = img("pexels-photo-37677394-1920w.jpeg")
IMG_RESTORE = img("Screenshot+2026-11-17+at+4.52.47-PM-1920w.png")
IMG_INSURANCE = img("insurance+claim-1920w.webp")
IMG_REPAIR = img("Roof+Repairs-1920w.jpg")
IMG_STORM = img("storm+damage+repair-1920w.jpg")
IMG_COMMERCIAL = img("commercial-roofing-1920w.jpg")
# Do not use 04-ee4676b9 (photo of a former partner who must not appear on the
# site, owner request Dec 2026).
IMG_GUTTER = img("Screenshot+2023-10-25+9.18.20+AM-1920w.png")

GALLERY = [
    ("08", "jpg", "Brick home with a steep new roof completed by ACE Roofing in Dallas-Fort Worth"),
    ("Screenshot+2023-10-25+9.19.48+AM", "png", "Aerial view of a house with orange roof tiles surrounded by green trees"),
    ("Screenshot+2023-10-25+9.18.20+AM", "png", "Aerial view of a gray-roofed suburban house with a driveway and trees"),
    ("Screenshot+2023-10-25+9.21.41+AM", "png", "Aerial view of a large dark-roofed house surrounded by green trees"),
    ("Screenshot+2023-10-25+9.22.04+AM", "png", "Aerial view of a dark gray roof over a home with a wooden patio"),
    ("pexels-photo-37677394", "jpeg", "Newly installed residential shingle roof in the Dallas-Fort Worth area"),
    ("Screenshot+2026-11-17+at+4.52.47-PM", "png", "Recent ACE Roofing residential roofing project in North Texas"),
    ("Screenshot+2026-11-17+at+4.52.38-PM", "png", "Recent ACE Roofing residential roof replacement in DFW"),
]

e = html.escape

# --------------------------------------------------------------------------
# Icons
# --------------------------------------------------------------------------
ICON_PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
ICON_FB = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8V6.2c0-.8.2-1.2 1.4-1.2H17V2h-2.6C11.2 2 10 3.6 10 6.2V8H8v3h2v11h4V11h2.7l.3-3z"/></svg>'
ICON_IG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM21.9 7.9c-.1-1.6-.4-3-1.6-4.2-1.2-1.2-2.6-1.5-4.2-1.6C14.5 2 9.5 2 7.9 2.1c-1.6.1-3 .4-4.2 1.6C2.5 4.9 2.2 6.3 2.1 7.9 2 9.5 2 14.5 2.1 16.1c.1 1.6.4 3 1.6 4.2 1.2 1.2 2.6 1.5 4.2 1.6 1.6.1 6.6.1 8.2 0 1.6-.1 3-.4 4.2-1.6 1.2-1.2 1.5-2.6 1.6-4.2.1-1.6.1-6.6 0-8.2zm-2.1 10a3.3 3.3 0 0 1-1.9 1.9c-1.3.5-4.4.4-5.9.4s-4.6.1-5.9-.4a3.3 3.3 0 0 1-1.9-1.9c-.5-1.3-.4-4.4-.4-5.9s-.1-4.6.4-5.9a3.3 3.3 0 0 1 1.9-1.9c1.3-.5 4.4-.4 5.9-.4s4.6-.1 5.9.4a3.3 3.3 0 0 1 1.9 1.9c.5 1.3.4 4.4.4 5.9s.1 4.6-.4 5.9z"/></svg>'
ICON_TT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.6 5.8A4.3 4.3 0 0 1 15.5 3h-3.1v12.4a2.6 2.6 0 0 1-2.6 2.5 2.6 2.6 0 0 1 0-5.2c.3 0 .5 0 .8.1V9.6a5.8 5.8 0 0 0-.8-.1 5.7 5.7 0 1 0 5.7 5.7V9a7.4 7.4 0 0 0 4.3 1.4V7.3s-1.9.1-3.2-1.5z"/></svg>'
ICON_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 0 0-7-7zm0 9.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z"/></svg>'
ICON_CLOCK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm0 18a8 8 0 1 1 0-16 8 8 0 0 1 0 16zm.5-13H11v6l5.2 3.2.8-1.3-4.5-2.7z"/></svg>'


def social_links():
    return (
        f'<a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="ACE Roofing &amp; Construction on Facebook">{ICON_FB}</a>'
        f'<a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="ACE Roofing &amp; Construction on Instagram">{ICON_IG}</a>'
        f'<a href="{TIKTOK}" target="_blank" rel="noopener" aria-label="ACE Roofing &amp; Construction on TikTok">{ICON_TT}</a>'
    )


def review_links():
    return (f'<a href="{GOOGLE_PROFILE}" target="_blank" rel="noopener">Google</a> &middot; '
            f'<a href="{YELP}" target="_blank" rel="noopener">Yelp</a> &middot; '
            f'<a href="{BBB}" target="_blank" rel="noopener">BBB</a>')


def hours_html():
    rows = "".join(f"<li><span>{d}</span> <span>{h}</span></li>" for d, h in HOURS)
    return f'<ul class="hours">{rows}<li class="hours__note">{HOURS_NOTE}</li></ul>'


def credentials_html():
    return "".join(f'<div class="cred"><strong>{e(a)}</strong><span>{e(b)}</span></div>' for a, b in CREDENTIALS)


# --------------------------------------------------------------------------
# Page shell
# --------------------------------------------------------------------------
NAV = [
    ("Home", ""),
    ("About Us", "about-us/"),
    ("Our Services", "our-services/"),
    ("Recent Projects", "gallery/"),
    ("Contact Us", "contact/"),
]

SERVICES_MENU = [
    ("Roof Maintenance & Small Repairs", "our-services/roof-maintenance/", False),
    ("Roof Leak & Shingle Repair", "our-services/residential-roofing/roof-repair/", True),
    ("Residential Roofing", "our-services/residential-roofing/", False),
    ("Roof Replacement", "our-services/residential-roofing/roof-replacement/", True),
    ("Storm & Hail Damage", "our-services/residential-roofing/storm-damage-repair/", True),
    ("Roof Restoration", "our-services/residential-roofing/roof-restoration/", True),
    ("Insurance Claims", "resources/roof-insurance-claim-texas/", True),
    ("Gutters", "our-services/gutters/", False),
    ("Window Screens & Cleaning", "our-services/window-screens-cleaning/", False),
    ("Painting & Staining", "our-services/painting-staining/", False),
]


def header(r, path):
    items = []
    for label, href in NAV:
        current = ' aria-current="page"' if href == path or (href and path.startswith(href) and href != "") else ""
        if href == "" and path == "":
            current = ' aria-current="page"'
        if label == "Our Services":
            sub = "".join(
                f'<li{" class=\"sub\"" if is_sub else ""}><a href="{r}{h}">{e(l)}</a></li>'
                for l, h, is_sub in SERVICES_MENU
            )
            items.append(
                f'<li class="has-dropdown"><a class="nav__link" href="{r}{href}"{current} aria-haspopup="true" aria-expanded="false">'
                f'{e(label)}<span class="nav__caret" aria-hidden="true">&#9662;</span></a>'
                f'<ul class="dropdown">{sub}</ul></li>'
            )
        else:
            items.append(f'<li><a class="nav__link" href="{r}{href}"{current}>{e(label)}</a></li>')

    return f"""<a class="skip-link" href="#main">Skip to content</a>
<div class="topbar">
  <div class="container">
    <span class="topbar__msg">{"Merry Christmas from ACE &bull; " if HOLIDAY else ""}Family-Owned &bull; Free Inspections &bull; 24/7 Emergency Storm &amp; Leak Service</span>
    <a href="tel:{PHONE}">Call or Text {PHONE_DISPLAY}</a>
    <div class="topbar__social">{social_links()}</div>
  </div>
</div>
<header class="site-header">
  <div class="container">
    <a class="logo" href="{r}" aria-label="ACE Roofing &amp; Construction home">
      <img src="{sized(LOGO, 200)}" srcset="{sized(LOGO, 200)} 200w, {sized(LOGO, 300)} 300w, {sized(LOGO, 400)} 400w" sizes="(max-width: 960px) 158px, 186px" alt="ACE Roofing &amp; Construction - Denton County and Dallas-Fort Worth roofing contractor" width="186" height="64">
    </a>
    <nav class="nav" aria-label="Main">
      <ul class="nav__list">
        {''.join(items)}
      </ul>
      <a class="btn header-call" href="tel:{PHONE}">{ICON_PHONE} Click To Call</a>
    </nav>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false"><span></span></button>
  </div>
</header>"""


def badges_html():
    return "".join(
        f'<img src="{sized(img(f), 360)}" alt="{e(a)}" loading="lazy" decoding="async" width="{bw}" height="{bh}">' for f, a, bw, bh in BADGES
    ) + f'<div class="creds">{credentials_html()}</div>'


def footer(r):
    services = "".join(f'<li><a href="{r}{h}">{e(l)}</a></li>' for l, h, _ in SERVICES_MENU)
    pages = "".join(f'<li><a href="{r}{h}">{e(l)}</a></li>' for l, h in NAV + FOOTER_EXTRA)
    area_links = ", ".join(area_link(r, c) for c in PRIORITY_AREAS)
    return f"""<footer class="site-footer">
  <div class="footer-badges">
    <div class="container badges">{badges_html()}</div>
  </div>
  {LIGHTS if HOLIDAY else ""}
  {'<p class="holiday-greeting">Merry Christmas &amp; Happy New Year from our family to yours!</p>' if HOLIDAY else ""}
  <div class="container footer-main">
    <div>
      <img class="footer-logo" src="{sized(LOGO_WHITE, 600)}" alt="ACE Roofing &amp; Construction" loading="lazy" decoding="async" width="240" height="82">
      <p>Family-owned roofing and exterior company based in Denton County, serving homeowners across Dallas-Fort Worth. Don&rsquo;t gamble your roof &mdash; bet on ACE.</p>
      <div class="social">{social_links()}</div>
      <p class="footer-reviews">Read our reviews: {review_links()}</p>
    </div>
    <div>
      <p class="footer-title">Company</p>
      <ul>{pages}</ul>
    </div>
    <div>
      <p class="footer-title">Services</p>
      <ul>{services}</ul>
    </div>
    <div>
      <p class="footer-title">Contact</p>
      <ul>
        <li><a href="tel:{PHONE}">{PHONE_DISPLAY}</a> (call or text)</li>
        {f'<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>' if EMAIL else ""}
        <li>Based in Denton County, serving all of DFW</li>
      </ul>
      {hours_html()}
      <p style="margin-top:18px"><a class="btn" href="{r}contact/">Contact Us Today!</a></p>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="container">
      <span>&copy; <span data-year>2026</span> {LEGAL_NAME}. All Rights Reserved.</span>
      <span>Roofing in {area_links} &amp; surrounding DFW communities</span>
    </div>
  </div>
</footer>
<div class="mobile-call"><a href="tel:{PHONE}">Call Now</a><a href="{SMS}">Text A Photo</a></div>"""


# Priority cities (larger homes) each get their own page under service-areas/.
PRIORITY_AREAS = ["Denton", "Southlake", "Colleyville", "Flower Mound", "Highland Village", "Argyle", "Northlake",
                  "Justin", "Frisco", "Prosper", "Celina", "McKinney", "Allen", "Lucas", "Parker", "Fairview"]
# Listed only (no page of their own yet). Dallas, Fort Worth and Plano keep
# their existing pages.
ALSO_SERVING = ["Lewisville", "Carrollton", "Coppell", "The Colony", "Little Elm", "Corinth", "Trophy Club", "Roanoke",
                "Keller", "Grapevine", "Irving", "Addison", "Richardson", "Arlington", "Mansfield", "Midlothian",
                "Waxahachie", "Ovilla", "Red Oak", "DeSoto", "Duncanville", "Dallas", "Fort Worth", "Plano"]
COUNTIES = ["Denton", "Collin", "Dallas", "Tarrant", "Ellis"]
AREAS = PRIORITY_AREAS + ALSO_SERVING


def _slug(c):
    return c.lower().replace(" ", "-")


CITY_PAGES = {c: f"service-areas/{_slug(c)}/" for c in PRIORITY_AREAS + ["Dallas", "Fort Worth", "Plano"]}
FOOTER_EXTRA = [("Service Areas", "service-areas/"), ("Roofing Resources", "resources/")]


def area_link(r, city):
    if city in CITY_PAGES:
        return f'<a href="{r}{CITY_PAGES[city]}">{e(city)}</a>'
    return e(city)


BUSINESS_ID = SITE + "/#business"

BUSINESS = {
    "@type": "RoofingContractor",
    "@id": BUSINESS_ID,
    "name": NAME,
    "legalName": LEGAL_NAME,
    "alternateName": ["ACE Roofing", "Ace Roofing and Construction"],
    "description": "Family-owned residential roofing and exterior company based in Denton County, Texas, serving Dallas-Fort Worth: roof maintenance and small repairs, annual roof tune-ups, roof replacement, hail and storm damage, insurance claim documentation, gutters, window screens and cleaning, painting and staining. Free inspections and 24/7 emergency storm and leak service.",
    "foundingDate": FOUNDED,
    "founder": {"@type": "Person", "name": OWNER},
    "url": SITE + "/",
    "logo": LOGO,
    "image": OG_IMAGE,
    "telephone": "+1-" + PHONE,
    "priceRange": "$$",
    "areaServed": [{"@type": "AdministrativeArea", "name": "Dallas-Fort Worth metroplex, Texas"}]
    + [{"@type": "AdministrativeArea", "name": f"{c} County, TX"} for c in COUNTIES]
    + [{"@type": "City", "name": f"{c}, TX"} for c in AREAS],
    "knowsAbout": ["Roof maintenance", "Annual roof tune-up", "Roof leak repair", "Pipe jack and vent boot replacement",
                   "Flashing repair", "Roof replacement", "Hail damage roof repair", "Storm damage roof repair",
                   "Emergency roof tarping", "Roofing insurance claim documentation", "Class 4 impact-resistant shingles",
                   "Standing seam metal roofing", "Stone-coated steel roofing", "Tile roofing", "Slate and synthetic slate roofing",
                   "Gutter installation, repair and cleaning", "Window screens", "Window cleaning", "Exterior painting and staining"],
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
         "opens": "08:00", "closes": "18:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday"], "opens": "08:00", "closes": "14:00"},
    ],
    "contactPoint": [{"@type": "ContactPoint", "telephone": "+1-" + PHONE, "contactType": "customer service",
                      "areaServed": "US-TX", "availableLanguage": "English"}],
    "sameAs": [FACEBOOK, INSTAGRAM, TIKTOK, YELP, BBB],
}

if EMAIL:
    BUSINESS["email"] = EMAIL

PAGES = []  # (path) for sitemap


def minify_css(css):
    css = _re.sub(r"/\*.*?\*/", "", css, flags=_re.S)
    css = _re.sub(r"\s+", " ", css)
    css = _re.sub(r"\s*([{};,>])\s*", r"\1", css)
    css = _re.sub(r"([{;])\s*([a-z-]+)\s*:\s*", r"\1\2:", css)
    css = css.replace(";}", "}")
    return css.strip()


def minify_js(js):
    js = _re.sub(r"/\*.*?\*/", "", js, flags=_re.S)
    out = []
    for line in js.splitlines():
        t = line.strip()
        if not t or t.startswith("//"):
            continue
        out.append(t)
    return "\n".join(out)


with open(os.path.join(OUT, "assets", "css", "styles.css")) as _f:
    INLINE_CSS = minify_css(_f.read())
if HOLIDAY:
    with open(os.path.join(OUT, "assets", "css", "holiday.css")) as _f:
        INLINE_CSS += minify_css(_f.read())
with open(os.path.join(OUT, "assets", "js", "main.js")) as _f:
    INLINE_JS = minify_js(_f.read())

# Switches the Google Fonts stylesheet on once it has loaded (replaces an
# inline onload="" handler, which a strict Content-Security-Policy blocks).
FONT_JS = ("(function(l){if(!l)return;var f=function(){l.media='all'};"
           "if(l.sheet)f();else l.addEventListener('load',f)})(document.getElementById('gfonts'));")


# Google Analytics 4. gtag.js is loaded from this hashed inline script (allowed
# by the CSP's 'strict-dynamic') through a Trusted Types policy that only
# accepts Google's own URL.
GA_ID = "G-7Q5J23P749"
GA_JS = (
    "window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
    "gtag('js',new Date());gtag('config','" + GA_ID + "');"
    "(function(){var u='https://www.googletagmanager.com/gtag/js?id=" + GA_ID + "',s=document.createElement('script');"
    "s.async=true;var p=window.trustedTypes&&trustedTypes.createPolicy?trustedTypes.createPolicy('gtag-loader',"
    "{createScriptURL:function(x){if(x===u)return x;throw new Error('Blocked script URL');}}):null;"
    "s.src=p?p.createScriptURL(u):u;document.head.appendChild(s);})();"
)


def _sha256(code):
    import base64
    import hashlib
    return "'sha256-" + base64.b64encode(hashlib.sha256(code.encode("utf-8")).digest()).decode() + "'"


# Strict CSP (Lighthouse "Ensure CSP is effective against XSS attacks" and
# "Mitigate DOM-based XSS with Trusted Types"). Only the two inline scripts
# above, identified by their hashes, may run. 'unsafe-inline' and https: are
# ignored by modern browsers when hashes + 'strict-dynamic' are present; they
# only keep very old browsers working. GitHub Pages can't send headers, so it
# goes in a <meta> tag.
CSP = "; ".join([
    f"script-src {_sha256(GA_JS)} {_sha256(FONT_JS)} {_sha256(INLINE_JS)} 'strict-dynamic' 'unsafe-inline' https:",
    "object-src 'none'",
    "base-uri 'none'",
    "form-action 'self'",
    "require-trusted-types-for 'script'",
    "upgrade-insecure-requests",
])


def canonical_for(path):
    return SITE + "/" + path


def breadcrumbs_schema(crumbs):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": canonical_for(path)}
            for i, (name, path) in enumerate(crumbs)
        ],
    }


def breadcrumbs_html(r, crumbs):
    items = []
    for i, (name, path) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append(f'<li aria-current="page">{e(name)}</li>')
        else:
            items.append(f'<li><a href="{r}{path}">{e(name)}</a></li>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><div class="container"><ol>{"".join(items)}</ol></div></nav>'


def page(path, title, description, body, crumbs=None, extra_schema=None, page_type="WebPage"):
    depth = path.count("/")
    r = "../" * depth if depth else "./"
    canonical = canonical_for(path)
    PAGES.append(path)
    main = body(r)

    graph = [BUSINESS, {
        "@type": page_type,
        "@id": canonical + "#webpage",
        "url": canonical,
        "name": title,
        "description": description,
        "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": NAME},
        "about": {"@id": BUSINESS_ID},
        "inLanguage": "en-US",
    }]
    if crumbs:
        full = [("Home", "")] + crumbs
        graph.append(breadcrumbs_schema(full))
        # visible breadcrumbs go right after the page hero
        idx = main.find("</section>")
        if idx != -1:
            idx += len("</section>")
            main = main[:idx] + "\n" + breadcrumbs_html(r, full) + main[idx:]
    if extra_schema:
        graph.extend(extra_schema)
    schema = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)

    # Preload the hero image (largest element on screen) so it shows faster.
    preload = ""
    m = _re.search(r'<img class="hero__bg" src="([^"]+)" srcset="([^"]+)" sizes="([^"]+)"', main)
    if m:
        preload = f'<link rel="preload" as="image" href="{m.group(1)}" imagesrcset="{m.group(2)}" imagesizes="{m.group(3)}" fetchpriority="high">'

    fonts = ("https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Poppins:wght@400;600"
             + ("&family=Great+Vibes" if HOLIDAY else "") + "&display=swap")
    doc = f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="preconnect" href="https://www.googletagmanager.com">
<script>{GA_JS}</script>
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{canonical}">
<meta name="geo.region" content="US-TX">
<meta name="geo.placename" content="Denton County, Dallas-Fort Worth">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="ACE Roofing &amp; Construction">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{OG_IMAGE}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(description)}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="theme-color" content="#000000">
<link rel="icon" type="image/png" href="{FAVICON}">
<link rel="apple-touch-icon" href="{FAVICON}">
<link rel="preconnect" href="https://irp.cdn-website.com" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{preload}
<style>{INLINE_CSS}</style>
<link id="gfonts" rel="stylesheet" href="{fonts}" media="print">
<script>{FONT_JS}</script>
<noscript><link rel="stylesheet" href="{fonts}"></noscript>
<script type="application/ld+json">{schema}</script>
</head>
<body{' class="holiday"' if HOLIDAY else ""}>
{header(r, path)}
<main id="main">
{'<div class="xmas-lights-top">' + LIGHTS + '</div>' if HOLIDAY else ""}
{main}
</main>
{footer(r)}
<script>{INLINE_JS}</script>
</body>
</html>
"""
    if HOLIDAY:
        doc = _re.sub(r'(<section class="(?:hero|section section--dark)\b[^"]*"[^>]*>|<footer class="site-footer">)', lambda m: m.group(1) + SNOW, doc)
    out_dir = os.path.join(OUT, path)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.html"), "w") as f:
        f.write(doc)
    return path


# --------------------------------------------------------------------------
# Shared blocks
# --------------------------------------------------------------------------
def inspection_form(heading_tag="h2"):
    hear = ["ACE Representative", "Referral", "Google", "Social Media"]
    checks = "".join(
        f'<label><input type="checkbox" name="heard_about" value="{e(h)}"> {e(h)}</label>' for h in hear
    )
    return f"""<form class="form-card" data-contact-form novalidate>
  <{heading_tag}>Request Your Free Inspection Today</{heading_tag}>
  <input type="hidden" name="_subject" value="New free inspection request — aceroofingtx.com">
  <div class="form-grid">
    <div class="field"><label for="fi-first">First Name</label><input id="fi-first" name="first_name" autocomplete="given-name" required></div>
    <div class="field"><label for="fi-last">Last Name</label><input id="fi-last" name="last_name" autocomplete="family-name" required></div>
    <div class="field"><label for="fi-email">Email</label><input id="fi-email" type="email" name="email" autocomplete="email" required></div>
    <div class="field"><label for="fi-phone">Phone #</label><input id="fi-phone" type="tel" name="phone" autocomplete="tel" required></div>
    <div class="field full"><label for="fi-city">City / Location</label><input id="fi-city" name="location" autocomplete="address-level2"></div>
    <div class="field full"><label for="fi-msg">Explain Your Project Needs</label><textarea id="fi-msg" name="message"></textarea></div>
    <fieldset class="field full"><legend>How Did You Hear About Us?</legend><div class="checks">{checks}</div></fieldset>
    <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="full"><button class="btn btn--block" type="submit">Submit</button></div>
  </div>
  <div class="form-status" role="status" aria-live="polite"></div>
</form>"""


def cta_band(r, text="Schedule A Free Roof Inspection Today!"):
    heading = f"<h2>{text}</h2>"
    if HOLIDAY:
        sub = "" if text == "Contact Us Today!" else f'<p class="cta-band__sub">{text}</p>'
        heading = f'<div><h2>Give Your Home the Gift of a Safe, Dry Roof This Christmas</h2>{sub}</div>'
    return f"""<section class="cta-band">
  <div class="container">
    {heading}
    <div class="actions">
      <a class="btn btn--dark" href="{r}contact/">Contact Us Today!</a>
      <a class="btn btn--dark" href="tel:{PHONE}">{PHONE_DISPLAY}</a>
    </div>
    <p class="cta-band__sms">Not sure what you need? <a href="{SMS}">Text us a photo</a>.</p>
  </div>
</section>"""


# The hero photo sits behind a dark overlay, so a lighter file looks the same.
HERO_SIZES = "(max-width: 960px) 60vw, 70vw"
HERO_WIDTHS = (480, 768, 1080)


def page_hero(r, title, intro, bg, button=True, alt=""):
    btn = (f'<div class="hero__actions hero__actions--center"><a class="btn" href="{r}contact/">Get A Free Inspection</a>'
           f'<a class="btn btn--outline" href="tel:{PHONE}">Call {PHONE_DISPLAY}</a></div>') if button else ""
    return f"""<section class="hero page-hero">
  {rimg(bg, alt, cls="hero__bg", priority=True, sizes=HERO_SIZES, widths=HERO_WIDTHS)}
  <div class="container">
    <h1>{e(title)}</h1>
    <p>{e(intro)}</p>
    {btn}
  </div>
</section>"""


CARD_TEXT = {
    "maintenance": ("Roof Maintenance & Tune-Ups", "Annual Check-Ups, Resealing & Small Repairs Before They Become Big Ones"),
    "repair": ("Roof Leak & Shingle Repair", "Leaks, Pipe Jacks, Vents, Flashing & Missing Shingles"),
    "replace": ("Roof Replacement", "Shingle, Metal, Tile & Slate Roofs Built To Last"),
    "storm": ("Storm & Hail Damage", "Inspections, Emergency Tarping & Repairs After A Storm"),
    "insurance": ("Insurance Claims", "We Meet Your Adjuster & Document The Damage"),
    "restore": ("Roof Restoration", "Repairs & Upkeep That Add Years To A Worn Roof"),
    "gutters": ("Gutters", "Gutter Installation, Repair & Cleaning"),
    "windows": ("Window Screens & Cleaning", "New Screens, Screen Repair & Window Cleaning"),
    "paint": ("Painting & Staining", "Exterior Paint, Trim, Fences & Wood Staining"),
}
CARD_LINK = {
    "maintenance": "our-services/roof-maintenance/",
    "repair": "our-services/residential-roofing/roof-repair/",
    "replace": "our-services/residential-roofing/roof-replacement/",
    "storm": "our-services/residential-roofing/storm-damage-repair/",
    "insurance": "resources/roof-insurance-claim-texas/",
    "restore": "our-services/residential-roofing/roof-restoration/",
    "gutters": "our-services/gutters/",
    "windows": "our-services/window-screens-cleaning/",
    "paint": "our-services/painting-staining/",
}
CARD_IMG = {
    "maintenance": IMG_REPAIR,
    "repair": img("Roof+Replacements-1920w.jpg"),
    "replace": IMG_REPLACE,
    "storm": IMG_STORM,
    "insurance": IMG_INSURANCE,
    "restore": IMG_RESTORE,
    "gutters": IMG_GUTTER,
    "windows": img("Screenshot+2023-10-25+9.22.04+AM-1920w.png"),
    "paint": img("08-1920w.jpg"),
}
HOME_CARDS = ["maintenance", "repair", "replace", "storm", "insurance", "gutters", "windows", "paint", "restore"]


def cards(r, keys, cls="cards", images=None):
    images = images or {}
    out = []
    for k in keys:
        t, s = CARD_TEXT[k]
        bg = images.get(k, CARD_IMG[k])
        out.append(
            f'<a class="card" href="{r}{CARD_LINK[k]}">'
            + rimg(bg, "", sizes="(max-width: 640px) 100vw, (max-width: 960px) 50vw, 400px", cls="card__bg",
                   w=800, h=760, widths=(480, 640, 800, 1080))
            + f'<div class="card__body"><h3>{e(t)}</h3><p>{e(s)}</p><span class="card__more">Learn More<span class="sr-only"> about {e(t)}</span></span></div></a>'
        )
    return f'<div class="{cls}">{"".join(out)}</div>'


def gallery_html(items, cls="gallery"):
    out = []
    for name, ext, alt in items:
        out.append(
            f'<a href="{CDN}{name}-1600w.{ext}" data-lightbox>'
            + rimg(f"{CDN}{name}-640w.{ext}", alt, sizes="(max-width: 640px) 100vw, (max-width: 960px) 50vw, 400px",
                   w=640, h=480, widths=(400, 640, 960))
            + '</a>'
        )
    return f'<div class="{cls}">{"".join(out)}</div>'


def testimonial(quote, name, source="Google review"):
    return (
        f'<figure class="testimonial"><div class="stars" role="img" aria-label="5 out of 5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>'
        f"<blockquote>{e(quote)}</blockquote><figcaption>{e(name)} &middot; {e(source)}</figcaption></figure>"
    )


# Real Google reviews (wording kept as written; "…" marks trimmed text).
REVIEW_JOHN = ("Noel put together a team that discovered 3 linings below the shingles… they also found a vent that a "
               "previous contractor must have broken off and, instead of replacing it, just covered the hole with lining "
               "and laid the roofing over it. I was impressed that these folks, who could have just laid the new roof and "
               "left, were professional enough to remove the lining, find and repair the damage, and restore the vent.")
HOME_REVIEWS = [
    ("I have had multiple roofers solicit us to check our roof and make up stories on the extensive damage the roof has… "
     "Noel who was a referral via my insurance agent came by checked and said nah it will take us a few 100$ maybe to patch "
     "some issues up, nothing extensive… I sleep better knowing I can rely on Noel when I need to get an honest assessment.",
     "Kranthi K."),
    ("I needed a roof repair quickly during the sale of my home, and Noel was able to come out immediately. He completed the "
     "repair promptly and provided all of the documentation and detailed photos needed for my inspection report, which made "
     "the process so much easier… His pricing was very fair, and his customer service was outstanding from start to finish.",
     "Asha D."),
    ("Getting a new roof has not been easier than with Ace Roofing. They educated me about my roof, showed me the damage, and "
     "guided me through the process dealing with my insurance. The new roof looks great and better than what I had before. "
     "Most importantly there were no surprises or headaches with my insurance company because Ace engaged them professionally.",
     "Sean B."),
    ("I chose Ace Roofing because Noel was very professional and took the time to explain the whole process for our roof "
     "replacement claim. When we discovered a leak in our roof, Noel sent out a crew to tarp our roof minutes after we got "
     "off the phone.",
     "Efrain H."),
    ("I called Noel from a FB referral and found him to be extremely knowledgeable and honest. He explained that my leak was "
     "minor and he could repair it… Noel did not try to upsell me and was honest about the minor damage… I have finally found "
     "an honest roofer who is all about making his customers happy and building a great reputation.",
     "Yvonne P."),
    ("Noel and his team were great to work with from start to finish. Noel was up front and honest regarding damage. His "
     "construction team was efficient and finished our roof in a single day. Highly recommend this company!",
     "Lisa J."),
]


def google_rating_line():
    return (f'<p class="center review-links" style="font-size:1.1rem;margin:0 0 30px">'
            f'<span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> '
            f'<strong>{GOOGLE_RATING}</strong> from <a href="{GOOGLE_PROFILE}" target="_blank" rel="noopener">'
            f'{GOOGLE_REVIEW_COUNT} Google reviews</a></p>')


def paras(*ps):
    return "".join(f"<p>{e(p)}</p>" for p in ps)


def badges_section():
    return ""


OFFERS = [
    ("Free Inspections", "Free roof inspections with photos of everything we find. No pressure, no obligation."),
    ("5-Year Workmanship Warranty", "Our labor is covered for 5 years, on top of the manufacturer's warranty on the materials."),
    ("Referral Rewards", "Send us a friend or neighbor: $100 for a referral, or $500 when your referral signs a roofing contract. Paid to you, the person who referred them.*"),
    ("Hometown Heroes", "Firefighters, police and military get an upgraded hip &amp; ridge cap at no extra cost on a retail (non-insurance) roof replacement.*"),
]


def offers_section(r):
    items = "".join(f'<div class="benefit"><h3>{t}</h3><p>{d}</p></div>' for t, d in OFFERS)
    return f"""<section class="section" id="offers">
  <div class="container">
    <div class="section-title center">
      <img class="spade-divider" src="{SPADE_BLACK}" alt="" width="70" height="72">
      <h2>Warranty &amp; Rewards</h2>
    </div>
    <div class="benefits">{items}</div>
    <p class="fine-print">*Restrictions apply; ask us for details. We never pay, waive, rebate or absorb an insurance deductible. Texas law requires homeowners to pay their deductible on every insurance claim, and none of these offers can be used toward it. The Hometown Heroes upgrade applies only to roofs not paid for by an insurance claim.</p>
  </div>
</section>"""


# --------------------------------------------------------------------------
# HOME
# --------------------------------------------------------------------------
FAQ = [
    (
        "Did You Experience a Bad Storm Recently?",
        [
            "If you live in Denton County or anywhere in Dallas-Fort Worth, it is important to schedule a roof inspection after your home goes through severe weather. The unpredictable nature of storms, high winds, hail, and falling debris can result in damage to your roof. By conducting a thorough roof inspection, our roofers can promptly identify any visible signs of damage, such as missing or damaged shingles, water stains or leaks, dents in your gutters, to name a few, ensuring that necessary repairs or maintenance are carried out promptly.",
            "Inspecting your roof after severe weather lets us fix existing damage and helps prevent further issues. Even minor damage, if left alone, can lead to leaks, water damage and structural problems down the line.",
            "Documenting the damage also matters if you file an insurance claim. We photograph everything we find and give you a written report, so you have clear evidence to send to your insurance company. Your insurer decides what your policy covers.",
            "Above all, the safety of your home and family comes first. Damaged roofs can pose safety risks, especially with loose or unstable materials, and an inspection finds those hazards early.",
            "Regular roof inspections are recommended at least once a year, even without a big storm. Our Annual Roof Tune-Up catches hidden damage early, reseals the spots that need it and comes with a photo report, saving you money and giving you peace of mind.",
        ],
    ),
    (
        "Has Your Roof Started Leaking?",
        [
            "If you notice a leak in your roof, schedule an inspection right away. A leak may look minor, but it can point to underlying damage that needs attention. Many leaks come from small, inexpensive parts like a cracked pipe jack, a worn vent boot or loose flashing, and we fix those every day.",
            "Early detection can save you from costly repairs and prevent further damage. Addressing a small leak promptly is always preferable to allowing it to worsen over time.",
            "Not sure what you are looking at? Text us a photo of the stain or the spot on the roof and we'll tell you what we think and whether it needs a visit.",
        ],
    ),
    (
        "Are You Missing Shingles on the Roof?",
        [
            "Missing shingles leave the underlayment exposed to sun and rain, which leads to leaks and further damage. Replacing a few blown-off shingles is a small, quick repair, and we check the rest of the roof while we are up there so nothing else gets missed.",
        ],
    ),
    (
        "Is the Fiberglass from the Asphalt Shingle Visible?",
        [
            "If you can see the fiberglass mat on your shingles, schedule an inspection as soon as possible. Visible fiberglass means the shingles have lost their protective granules and should be looked at by a professional.",
            "It is important to note that fiberglass is not typically intended to be exposed on asphalt shingle roofs. The presence of visible fiberglass could suggest that the shingles have deteriorated or experienced damage, compromising their effectiveness in protecting your property. We will examine the visible fiberglass and identify any underlying issues or potential damage that may require attention.",
        ],
    ),
    (
        "How Often Should You Have Your Roof Inspected?",
        [
            "As a general guideline, it is recommended to inspect your roof at least once a year. Regular roof inspections help identify any potential issues before they escalate into major problems, saving you from costly repairs and preventing further damage.",
            "Because North Texas weather is so hard on roofs, we suggest homeowners consider more frequent inspections. Extreme heat, storms, and high winds can have an impact on the condition of your roof. Therefore, scheduling inspections every six months or after significant weather events is advisable.",
        ],
    ),
]


def home_body(r):
    faq = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary><div class="faq__body">{paras(*a)}</div></details>'
        for i, (q, a) in enumerate(FAQ)
    )
    return f"""<section class="hero hero--home">
  {rimg(img("Screenshot+2023-10-25+9.18.25+AM-1920w.png"), "Aerial view of a Dallas-Fort Worth home roof", cls="hero__bg", priority=True, sizes=HERO_SIZES, widths=HERO_WIDTHS)}
  <div class="container">
    <div>
      {'<p class="holiday-pill">Merry Christmas, Dallas-Fort Worth!</p>' if HOLIDAY else ""}
      <p class="hero__tagline">Don&rsquo;t Gamble Your Roof, Bet on ACE</p>
      <h1><span class="gold">Family-Owned Roofing Contractor</span> in Denton County &amp; Dallas-Fort Worth</h1>
      <ul class="hero__list">
        <li>Free Roof Inspections</li>
        <li>Roof Tune-Ups, Leaks &amp; Small Repairs</li>
        <li>Roof Replacement &amp; Storm Damage</li>
        <li>24/7 Emergency Storm &amp; Leak Service</li>
      </ul>
      <div class="hero__actions">
        <a class="btn" href="{r}contact/">Get A Free Inspection</a>
        <a class="btn btn--outline" href="tel:{PHONE}">{PHONE_DISPLAY}</a>
      </div>
      <p class="hero__sms">Not sure what you need? <a href="{SMS}">Text us a photo</a>.</p>
    </div>
    {inspection_form()}
  </div>
</section>

<section class="section section--light" id="inspection">
  <div class="container">
    <div class="section-title center">
      <img class="spade-divider" src="{SPADE_BLACK}" alt="" width="70" height="72">
      <h2>When Do You Need A Roof Inspection?</h2>
    </div>
    <div class="faq">{faq}</div>
  </div>
</section>

{cta_band(r)}

<section class="section" id="services">
  <div class="container">
    <div class="section-title center">
      <img class="spade-divider" src="{SPADE_GOLD}" alt="" width="70" height="72">
      <h2>Roofing &amp; Exterior Services</h2>
      <p>No job too small. We lead with maintenance and small repairs, because a small fix today can save you a whole roof later.</p>
    </div>
    {cards(r, HOME_CARDS)}
  </div>
</section>

<section class="section section--light" id="projects">
  <div class="container">
    <div class="section-title center">
      <h2>Check Out Our Recent Projects</h2>
    </div>
    {gallery_html(GALLERY)}
    <p class="center" style="margin-top:36px"><a class="btn btn--dark" href="{r}gallery/">View All Projects</a></p>
  </div>
</section>

<section class="section" id="why-ace">
  <div class="container split split--top">
    <div>
      {rimg(img("Screenshot+2023-10-25+9.22.04+AM-1920w.png"), "Aerial view of a Dallas-Fort Worth home with a new roof by ACE Roofing", sizes="(max-width: 960px) 100vw, 570px", cls="rounded", w=1200, h=800, widths=(480, 768, 1140))}
      <div class="testimonials" style="grid-template-columns:1fr;margin-top:30px">
        {testimonial(REVIEW_JOHN, "John")}
      </div>
    </div>
    <div class="prose">
      <img src="{SPADE_GOLD}" alt="" width="60" height="62" style="width:60px;height:auto;margin-bottom:14px">
      <h2>Why ACE?</h2>
      {paras(
        "ACE Roofing & Construction is a family-owned and family-run roofing company in Denton County. When you call ACE, you talk to us, not a call center.",
        "We stay small on purpose. We don't have a big office or a team of salespeople, so our time and money go into your roof and not into overhead. Every job carries our family's name.",
      )}
      <ul class="checklist">
        <li>Honest inspections, with photos of everything we find</li>
        <li>Insurance work: we meet with your adjuster and document the damage so nothing gets missed</li>
        <li>No job too small: leaks, pipe jacks, missing shingles, annual roof tune-ups</li>
        <li>CertainTeed and IKO certified, BBB Accredited since 2023</li>
        <li>5-year workmanship warranty and fully insured</li>
      </ul>
      <a class="btn" href="tel:{PHONE}">{ICON_PHONE.replace('<svg', '<svg width="18" height="18" style="fill:currentColor"')} Call {PHONE_DISPLAY}</a>
    </div>
  </div>
</section>

<section class="section section--light" id="service-areas">
  <div class="container narrow center">
    <span class="eyebrow">Service Areas</span>
    <h2>From Denton County To Southlake, Frisco, Prosper &amp; McKinney</h2>
    <p>We&rsquo;re based in Denton County and serve homeowners across Dallas-Fort Worth, including:</p>
    <ul class="areas">{"".join(f"<li>{area_link(r, c)}, TX</li>" for c in PRIORITY_AREAS)}</ul>
    <p class="areas-also">Also serving {", ".join(e(c) for c in ALSO_SERVING)}, and all of {", ".join(COUNTIES[:-1])} and {COUNTIES[-1]} counties.</p>
    <p><a href="{r}service-areas/">See all the areas we serve &rarr;</a></p>
    <p>Not sure if we cover your neighborhood? Call or text <a href="tel:{PHONE}">{PHONE_DISPLAY}</a>.</p>
  </div>
</section>

{offers_section(r)}

<section class="section section--dark" id="reviews">
  <div class="container">
    <div class="section-title center">
      <img class="spade-divider" src="{SPADES_ROW}" alt="" style="width:200px" width="200" height="38">
      <h2>Why People Believe In Us!</h2>
    </div>
    {google_rating_line()}
    <div class="testimonials">
      {"".join(testimonial(q, n) for q, n in HOME_REVIEWS)}
    </div>
    <p class="center" style="margin-top:36px">Had work done by ACE? <a class="btn" href="{GOOGLE_REVIEW}" target="_blank" rel="noopener">Leave Us A Google Review</a></p>
    <p class="center review-links">See more reviews on {review_links()}</p>
  </div>
</section>

{cta_band(r, "Contact Us Today!")}"""


page(
    "",
    "Roofing Contractor in Denton County & DFW | ACE Roofing & Construction",
    "Family-owned roofer in Denton County serving DFW: roof tune-ups, leak repair, roof replacement, hail damage, gutters & painting. Free inspections, 24/7 service.",
    home_body,
    extra_schema=[{
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(a)}}
            for q, a in FAQ
        ],
    }],
)


# --------------------------------------------------------------------------
# ABOUT
# --------------------------------------------------------------------------
def about_body(r):
    expect = [
        "Honest inspections, with photos of everything we find",
        "Insurance work: we meet with your adjuster and document the damage so nothing gets missed",
        "No job too small: leaks, pipe jacks, missing shingles, annual roof tune-ups",
        "Gutters, window screens, window cleaning, painting &amp; staining",
        "BBB Accredited since 2023",
    ]
    exp = "".join(f"<li>{x}</li>" for x in expect)
    return f"""{page_hero(r, "About ACE Roofing & Construction", "A family-owned and family-run roofing company in Denton County. When you call ACE, you talk to us, not a call center.", img("ace-crew-installing-shingles-1920w.jpg"), alt="ACE Roofing & Construction crew installing new shingles on a North Texas home")}

<section class="section">
  <div class="container split">
    <div class="prose">
      <span class="eyebrow">Who We Are</span>
      <h2>Family-Owned In Denton County</h2>
      <p>ACE Roofing &amp; Construction is a family-owned and family-run roofing company in Denton County. {OWNER} owns the business, and our family handles the day-to-day work. When you call ACE, you talk to us, not a call center.</p>
      <p>We started ACE because we&rsquo;d seen how many roofing companies treat people. Homeowners get pressured, overcharged, or left with a mess once the check clears. Crews get worked hard and treated like they don&rsquo;t matter. We wanted to run a company that does it differently, and that gives back to the community it works in.</p>
    </div>
    <div class="photo-grid">
      {rimg(img("ace-team-member-roof-selfie-tall-1920w.jpg"), "ACE Roofing & Construction team member on a shingle roof in North Texas", sizes="(max-width: 960px) 50vw, 280px", w=600, h=800, widths=(320, 480, 640))}
      {rimg(img("ace-team-client-consultation-1920w.jpg"), "ACE Roofing & Construction reviewing a roofing project with a homeowner", sizes="(max-width: 960px) 50vw, 280px", w=600, h=800, widths=(320, 480, 640))}
    </div>
  </div>
</section>

<section class="section section--light">
  <div class="container split">
    {rimg(img("touch_v1-1920w.png"), "ACE Roofing & Construction roofer on a newly installed shingle roof in North Texas", sizes="(max-width: 960px) 100vw, 570px", cls="rounded", w=1200, h=800, widths=(480, 768, 1140))}
    <div class="prose">
      <span class="eyebrow">Our Roots</span>
      <h2>Rooted In The Trade</h2>
      <p>Our roots are in the trade. Noel has been in construction since 2016. He started as a helper and worked his way up to superintendent. Along the way he spent years as a framing and drywall foreman running crews, then ran his own drywall and interior repair company before moving into roofing in 2020. He knows how a house goes together, so he knows what to look for when something goes wrong.</p>
      <p>We stay small on purpose. We don&rsquo;t have a big office or a team of salespeople, so our time and money go into your roof and not into overhead. Our boys have grown up around this work, and every job carries our family&rsquo;s name.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="container narrow prose">
    <div class="section-title center">
      <img class="spade-divider" src="{SPADE_GOLD}" alt="" width="70" height="72">
      <h2>What You Can Expect From Us</h2>
    </div>
    <ul class="checklist">{exp}</ul>
    <p>We serve homeowners across Dallas&ndash;Fort Worth, from Denton County to Southlake, Flower Mound, Frisco, Prosper and McKinney. <a href="{r}service-areas/">See all service areas</a>.</p>
    <p><strong>Not sure what you need? <a href="{SMS}">Text us a photo</a>.</strong></p>
    <div class="creds creds--light" style="margin-top:24px">{credentials_html()}</div>
  </div>
</section>

{cta_band(r)}"""


page(
    "about-us/",
    "About Us | Family-Owned Roofer in Denton County | ACE Roofing & Construction",
    "ACE Roofing & Construction is a family-owned roofing company in Denton County, owned by Barbara Ramirez. Honest inspections, insurance help, no job too small.",
    about_body,
    crumbs=[("About Us", "about-us/")],
    page_type="AboutPage",
)


MATERIALS = [
    ("Architectural &amp; Designer Shingles", "Dimensional and designer shingles from CertainTeed and IKO, in colors that fit your HOA."),
    ("Class 4 Impact-Resistant Shingles", "Built to stand up better to North Texas hail. Many insurers offer a discount; ask your agent."),
    ("Standing Seam Metal", "Long-lasting, clean-lined metal roofing for homes and accents."),
    ("Stone-Coated Steel", "The look of shake, tile or shingle with the strength of steel."),
    ("Concrete &amp; Clay Tile", "Classic tile roofs, plus tile repair and underlayment replacement."),
    ("Slate &amp; Synthetic Slate", "Natural slate and lighter synthetic slate for high-end homes."),
]


def materials_section(r):
    items = "".join(f'<div class="benefit"><h3>{t}</h3><p>{d}</p></div>' for t, d in MATERIALS)
    return f"""<section class="section section--light" id="materials">
  <div class="container">
    <div class="section-title center">
      <span class="eyebrow">Roof Types We Install</span>
      <h2>Shingle, Metal, Tile &amp; Slate</h2>
      <p>CertainTeed and IKO certified. We help you pick the right roof for your home, your budget and your HOA.</p>
    </div>
    <div class="benefits benefits--3">{items}</div>
  </div>
</section>"""


# --------------------------------------------------------------------------
# SERVICES OVERVIEW / RESIDENTIAL
# --------------------------------------------------------------------------
def services_body(r):
    return f"""{page_hero(r, "Roofing & Exterior Services in Dallas-Fort Worth", "Roof maintenance and small repairs, roof replacement, storm and hail damage, insurance claims, gutters, window screens and cleaning, and painting and staining for homeowners across DFW.", img("Screenshot+2023-10-25+9.18.25+AM-1920w.png"), alt="Aerial view of a Dallas-Fort Worth neighborhood roof")}
<section class="section">
  <div class="container">
    <div class="section-title center"><span class="eyebrow">Start Here</span><h2>Roof Maintenance &amp; Small Repairs</h2>
      <p>Annual Roof Tune-Up, leak repair, pipe jacks and vent boots, missing shingles, chimney and wall flashing, roof vents. Not sure what you need? <a href="{SMS}">Text us a photo</a>.</p></div>
    {cards(r, ["maintenance", "repair"], "cards cards--2")}
  </div>
</section>
<section class="section section--light">
  <div class="container">
    <div class="section-title center"><span class="eyebrow">Roofing</span><h2>Roof Replacement, Storms &amp; Insurance</h2></div>
    {cards(r, ["replace", "storm", "insurance", "restore"], "cards cards--2")}
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-title center"><span class="eyebrow">Exterior</span><h2>Gutters, Windows &amp; Paint</h2></div>
    {cards(r, ["gutters", "windows", "paint"])}
  </div>
</section>
{materials_section(r)}
<section class="section section--light">
  <div class="container split split--top">
    <div class="prose">
      <span class="eyebrow">Residential Roofing</span>
      <h2>Roofing For DFW Homeowners</h2>
      <p>From a few blown-off shingles to a complete tear-off, ACE handles every kind of residential roofing project in the Dallas-Fort Worth area. We start with a free roof inspection, explain exactly what we find, and only recommend a full replacement when it is truly the most cost-effective option for your family.</p>
      <p><a href="{r}our-services/residential-roofing/">Explore residential roofing &rarr;</a></p>
    </div>
    <div class="prose">
      <span class="eyebrow">Exterior Services</span>
      <h2>More Than Roofs</h2>
      <p>While we&rsquo;re at your home, we can take care of the rest of the outside too: <a href="{r}our-services/gutters/">gutter installation, repair and cleaning</a>, <a href="{r}our-services/window-screens-cleaning/">window screens and window cleaning</a>, and <a href="{r}our-services/painting-staining/">exterior painting and staining</a>. One company, one phone number.</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="container split split--top">
    <div class="prose">
      <span class="eyebrow">Repair Or Replace?</span>
      <h2>Choosing The Right Fix For Your Roof</h2>
      <p>Most roofs don&rsquo;t need to be replaced the first time something goes wrong. A few missing shingles, a cracked pipe boot or loose flashing around a chimney can usually be repaired in a single visit. A repair makes sense when the damage is limited to one area and the rest of the roof still has years of life left.</p>
      <p>Replacement makes more sense when the shingles are near the end of their life, when damage is spread across several slopes, or when leaks keep coming back after repairs. If hail or wind caused widespread damage, your insurance policy may cover a full replacement. Roof restoration sits in between: repairs plus a protective coating that can add years to a roof that is worn but still sound.</p>
      <p>We explain what we find on every inspection, with photos, so you can see the problem for yourself before you decide.</p>
    </div>
    <div class="prose">
      <span class="eyebrow">Storms &amp; Insurance</span>
      <h2>Help After Hail And Wind Damage</h2>
      <p>North Texas sees hail and high winds every year, mostly in spring. After a storm, we inspect your roof, gutters, vents and siding, photograph every sign of damage and give you a written report you can send to your insurance company. When the adjuster comes out, we meet them on the roof and show them what we documented. If your roof is open to the weather, we tarp it the same day.</p>
      <p>Your insurance company decides what the claim covers, and Texas law requires you to pay your deductible. Be wary of any contractor who offers to waive it. Read <a href="{r}resources/roof-insurance-claim-texas/">how a roof insurance claim works in Texas</a> for the full process.</p>
      <p>Not sure where to start? <a href="{r}contact/">Request a free roof inspection</a> or <a href="{SMS}">text us a photo</a>.</p>
    </div>
  </div>
</section>
{cta_band(r)}"""


page(
    "our-services/",
    "Roofing & Exterior Services in DFW | ACE Roofing & Construction",
    "Roof tune-ups, leak & pipe jack repair, roof replacement, hail damage, insurance claims, gutters, window screens & cleaning, painting & staining across DFW.",
    services_body,
    crumbs=[("Our Services", "our-services/")],
    page_type="CollectionPage",
)


def residential_body(r):
    return f"""{page_hero(r, "Residential Roofing in Dallas-Fort Worth", "From a cracked pipe jack to a full tear-off on a large custom home, ACE Roofing & Construction handles it, starting with a free inspection.", img("Screenshot+2026-11-17+at+4.52.27-PM-1920w.png"), alt="Residential roof by ACE Roofing & Construction in Dallas-Fort Worth")}
<section class="section">
  <div class="container">
    {cards(r, ["maintenance", "repair", "replace", "storm"], "cards cards--2")}
  </div>
</section>
{materials_section(r)}
<section class="section section--light">
  <div class="container narrow prose center">
    <img class="spade-divider" src="{SPADE_BLACK}" alt="" width="70" height="72">
    <h2>Protecting North Texas Homes From Hail, Wind &amp; Heat</h2>
    <p>Dallas-Fort Worth roofs take a beating: spring hail storms, high winds and long stretches of extreme summer heat all shorten the life of shingles, flashing and underlayment. We inspect, maintain, repair and replace roofs on homes throughout the metroplex, so small problems get fixed before they turn into leaks, water damage or structural issues.</p>
    <p>Every project starts with a free roof inspection. If your roof was damaged in a storm, we photograph and document the damage for your insurance claim. And if you have an emergency, we&rsquo;re available 24/7 for storm and leak calls.</p>
    <a class="btn" href="{r}contact/">Schedule A Free Inspection</a>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-title center">
      <h2>Signs Your Home&rsquo;s Roof Needs Attention</h2>
    </div>
    <div class="benefits">
      <div class="benefit"><h3>Granules In The Gutters</h3><p>Asphalt shingles shed their protective granules as they age or after hail. Piles of gritty granules at the downspouts mean the shingles are wearing thin.</p></div>
      <div class="benefit"><h3>Water Stains On Ceilings</h3><p>Brown rings on a ceiling or in the attic usually point to a leak at flashing, a vent or a damaged section of shingles. Small leaks get worse fast in heavy rain.</p></div>
      <div class="benefit"><h3>Missing Or Lifted Shingles</h3><p>Strong winds can break the seal on shingles and lift or tear them off, leaving the underlayment exposed to sun and rain.</p></div>
      <div class="benefit"><h3>Dents After A Hail Storm</h3><p>Dents on gutters, vents, a mailbox or your car are a good sign the roof was hit too. Hail damage on shingles is often hard to see from the ground.</p></div>
    </div>
    <p class="center" style="margin-top:30px">Spotted one of these? Read our guide to <a href="{r}resources/how-to-tell-if-roof-has-hail-damage/">checking your roof for hail damage</a>, or call <a href="tel:{PHONE}">{PHONE_DISPLAY}</a> for a free inspection.</p>
  </div>
</section>
{cta_band(r)}"""


page(
    "our-services/residential-roofing/",
    "Residential Roofing in Dallas-Fort Worth | ACE Roofing & Construction",
    "Residential roofing in DFW: tune-ups, leak repair, replacement in shingle, metal, tile & slate, and hail damage with insurance documentation. Free inspections.",
    residential_body,
    crumbs=[("Our Services", "our-services/"), ("Residential Roofing", "our-services/residential-roofing/")],
    page_type="CollectionPage",
)


# --------------------------------------------------------------------------
# SERVICE DETAIL PAGES
# --------------------------------------------------------------------------
SERVICE_KEYS = {
    "our-services/residential-roofing/roof-replacement/": "replace",
    "our-services/residential-roofing/roof-repair/": "repair",
    "our-services/residential-roofing/roof-restoration/": "restore",
    "our-services/residential-roofing/storm-damage-repair/": "storm",
}
SEO = {
    "replace": ("Roof Replacement in Dallas-Fort Worth | ACE Roofing & Construction",
                "Roof replacement in DFW: architectural, Class 4, metal, stone-coated steel, tile and slate. CertainTeed & IKO certified, 5-year workmanship warranty.",
                "Roof Replacement in Dallas-Fort Worth"),
    "repair": ("Roof Leak Repair in Dallas-Fort Worth | ACE Roofing & Construction",
               "Roof leak repair in DFW: pipe jacks, vent boots, missing shingles, chimney and wall flashing, roof vents. No job too small. Text us a photo.",
               "Roof Repair in Dallas-Fort Worth"),
    "restore": ("Roof Restoration in Dallas-Fort Worth | ACE Roofing & Construction",
                "Roof restoration in Dallas-Fort Worth: repairs, cleaning and a protective coating to extend your roof's life and delay replacement. Free inspection.",
                "Roof Restoration in Dallas-Fort Worth"),
    "storm": ("Hail & Storm Damage Roof Repair in DFW | ACE Roofing & Construction",
              "Hail and storm damage roof repair in DFW: free inspection, emergency tarping, photo reports for your insurance claim, and we meet your adjuster. 24/7.",
              "Hail &amp; Storm Damage Roof Repair in Dallas-Fort Worth"),
}


def service_page(path, title, meta, h1, intro, hero_img, what_h, what, benefits_h, benefits, why_h, why, side_img):
    key = SERVICE_KEYS[path]
    service_name = h1
    title, meta, h1 = SEO[key]
    h1 = html.unescape(h1)
    others = [k for k in ["maintenance", "replace", "repair", "storm", "insurance"] if k != key]

    def body(r):
        b = "".join(f'<div class="benefit"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in benefits)
        return f"""{page_hero(r, h1, intro, hero_img, alt=f"{service_name} project by ACE Roofing in Dallas-Fort Worth")}
<section class="section">
  <div class="container split split--top">
    <div class="prose">
      <span class="eyebrow">The Process</span>
      <h2>{e(what_h)}</h2>
      {paras(*what)}
    </div>
    <div>
      {rimg(side_img, f"{service_name} by ACE Roofing in Dallas-Fort Worth, TX", sizes="(max-width: 960px) 100vw, 570px", cls="rounded", w=1200, h=800, widths=(480, 768, 1140))}
      <div style="margin-top:30px">{inspection_form("h3")}</div>
    </div>
  </div>
</section>
<section class="section section--light">
  <div class="container">
    <div class="section-title center">
      <img class="spade-divider" src="{SPADE_GOLD}" alt="" width="70" height="72">
      <h2>{e(benefits_h)}</h2>
    </div>
    <div class="benefits">{b}</div>
  </div>
</section>
<section class="section">
  <div class="container narrow prose center">
    <img class="spade-divider" src="{SPADE_BLACK}" alt="" width="70" height="72">
    <h2>{e(why_h)}</h2>
    {paras(*why)}
    <a class="btn" href="{r}contact/">Contact Us Today!</a>
  </div>
</section>
<section class="section section--light">
  <div class="container">
    <div class="section-title center">
      <h2>More Roofing Services in Dallas-Fort Worth</h2>
    </div>
    {cards(r, others[:3])}
  </div>
</section>
{cta_band(r)}"""

    page(
        path, title, meta, body,
        crumbs=[("Our Services", "our-services/"), ("Residential Roofing", "our-services/residential-roofing/"),
                (service_name, path)],
        extra_schema=[{
            "@type": "Service",
            "name": service_name,
            "serviceType": service_name,
            "description": meta,
            "provider": {"@id": BUSINESS_ID},
            "areaServed": [{"@type": "AdministrativeArea", "name": "Dallas-Fort Worth metroplex, Texas"}]
            + [{"@type": "City", "name": f"{c}, TX"} for c in AREAS],
            "url": canonical_for(path),
        }],
    )


service_page(
    "our-services/residential-roofing/roof-replacement/",
    "Residential Roof Replacement Services | ACE | Dallas, Fort Worth TX",
    "Roof replacement for homes across Dallas-Fort Worth.",
    "Roof Replacement",
    "ACE is your trusted partner for comprehensive roof replacement solutions. We bring our expertise and commitment to quality to every project, ensuring a seamless and robust roof over your head.",
    img("Screenshot+2026-11-17+at+4.52.27-PM-1920w.png"),
    "What is Residential Roof Replacement and The Process?",
    [
        "Residential roof replacement involves the complete replacement of an existing roof on a residential property. It is a meticulous process that encompasses the removal of old roof materials, thorough inspection and repair of the underlying structure if necessary, and the precise installation of new roofing materials to ensure a durable and watertight covering for the house. This essential service aims to maintain the integrity of a home's roof and safeguard it from the harsh elements.",
        "The process of residential roof replacement follows a systematic approach to achieve a successful outcome. It begins with an initial roof inspection by a professional roofing contractor to assess the condition of the existing roof and determine if a complete replacement is necessary. Once the decision is made, you choose your roofing material: architectural or designer shingles, Class 4 impact-resistant shingles, standing seam metal, stone-coated steel, concrete or clay tile, or slate and synthetic slate. We are CertainTeed and IKO certified. The old roof materials are then carefully removed, allowing the roofing contractor to inspect and repair the underlying structure as needed. Following this, the installation process commences, involving the strategic placement and securing of each roofing component. From drip edges to underlayment, flashing to ventilation, every step is executed meticulously to create a robust and watertight roof. Ultimately, the completion of the residential roof replacement is marked by a thorough clean-up and final inspection to ensure adherence to quality standards and specifications.",
    ],
    "The Benefits Of Having A Roof Replacement Service",
    [
        ("Increase Home Value", "Installing a new roof can significantly increase the value of a home. It enhances curb appeal and provides potential buyers with confidence in the overall condition of the property."),
        ("Maintain Insurance Coverage", "Insurance companies often require homes to have a well-maintained and structurally sound roof to provide coverage. By replacing an old roof, homeowners can ensure they meet insurance requirements and maintain coverage."),
        ("Improve Energy Efficiency", "A new roof with modern materials and proper insulation can improve a home's energy efficiency. It helps regulate temperature, reduce heating and cooling costs, and create a more comfortable living environment."),
        ("Enhance Aesthetics", "Replacing an old roof gives homeowners the opportunity to update the look of their home. With a new roof, they can choose from a variety of materials, colors, and styles to improve the overall appearance and give their home a fresh makeover."),
    ],
    "Why ACE for Residential Roof Replacement Service?",
    [
        "Every ACE roof replacement comes with our 5-year workmanship warranty, on top of the manufacturer's warranty on the materials. ACE Roofing & Construction is a family-owned roofing company specializing in residential roof replacement. We have a team of experienced professionals who are well-versed in residential roof replacements. Our roofers have the knowledge and skills to assess the condition of roofs, recommend suitable replacement options, and execute the installation with precision and quality craftsmanship.",
        "Being based in the Dallas-Fort Worth Texas area, we at ACE understand the unique roofing needs of homeowners in the region. We are familiar with local weather conditions and regulations, ensuring that our clients' roof replacements are tailored to withstand the specific challenges faced in the area. Rest assured that we will only recommend a complete overhaul if we see that it is the most cost-effective and efficient option for you and your family. Call us today to schedule a free roof inspection and to learn more about our services.",
    ],
    IMG_REPLACE,
)

service_page(
    "our-services/residential-roofing/roof-repair/",
    "Residential Roof Repair Services | ACE | Dallas, Fort Worth TX",
    "ACE - Reliable roof repair services for your home in Dallas-Fort Worth. Leaks, shingles, flashing and storm damage. Contact us today!",
    "Roof Repair",
    "ACE is your reliable provider of superior roof repair services. We specialize in delivering professional, high-quality roofing solutions designed to meet the unique needs of your home.",
    img("Screenshot+2026-11-17+at+4.52.47-PM-1920w.png"),
    "What is Residential Roof Repair and The Process?",
    [
        "Residential roof repair is a specialized discipline that focuses on diagnosing and rectifying issues associated with the structural integrity and functionality of a home's roof. This practice requires a deep understanding of roofing systems and their components, as well as the ability to apply this knowledge to ensure the roof's optimal performance and aesthetics. Common repairs include roof leaks, pipe jack and vent boot replacement, missing or blown-off shingles, chimney and wall flashing, and roof vent replacement. No job is too small, and if you're not sure what you need, text us a photo.",
        "At ACE, our process for repairing roofs is thorough and meticulous. We begin with a comprehensive roof inspection to identify the problem areas. Based on our findings, we devise a detailed plan that addresses the issues while considering your budget and timeline. Our team of experienced roofers then executes this plan with precision and efficiency. The importance of hiring professional residential roofing contractors who are currently based in your area cannot be overstated; proper roof repair requires specialized knowledge and skills to ensure your roof remains durable and effective for years to come.",
    ],
    "The Benefits Of Having A Residential Roof Repair Service",
    [
        ("Extended Lifecycle", "One of the most significant benefits of timely, professional roof repair is the extended lifecycle of your roof. Regular maintenance and prompt repairs can prevent minor issues from escalating into major problems, thereby prolonging the roof's lifespan."),
        ("Cost-Effectiveness", "Professional roof repair contractors have access to quality materials at lower costs due to their relationships with suppliers. Our expertise in the field helps ensure effective and efficient repairs, reducing the potential for additional costs."),
        ("Energy Efficiency", "Properly maintained roofs contribute to a home's energy efficiency. We can help you ensure proper insulation and ventilation, which can significantly minimize heating and cooling costs."),
        ("Warranty Protection", "Many professional roofing companies offer warranties on their work. This warranty protection means that if issues arise within the specified period, the company will handle necessary repairs or replacements at no additional cost to you."),
    ],
    "Why ACE for Residential Roof Repair Service?",
    [
        "ACE is not just a roofing company, we are your trusted partners in maintaining the integrity of your home. Our extensive experience, coupled with our commitment to customer satisfaction, makes us the ideal choice for residential roof repair services in the Dallas-Fort Worth, Texas area. We take pride in our work and treat each project with the utmost professionalism and dedication.",
        "When you choose ACE, you are not just hiring a roofing contractor; you are investing in your peace of mind. We stand by the quality of our work and are always ready to go the extra mile to ensure your complete satisfaction. Don't let roof issues compromise your family's safety and bother you any longer. Contact us today for a comprehensive and professional roof repair service and for a free roof inspection. Let our expertise work for you.",
    ],
    IMG_REPAIR,
)

service_page(
    "our-services/residential-roofing/roof-restoration/",
    "Residential Roof Restoration | ACE | Dallas, Fort Worth TX",
    "ACE: Expert residential roof restoration services. Quality workmanship and exceptional customer service. Free roof inspection and consultation.",
    "Roof Restoration",
    "At ACE, we take pride in offering top-notch residential roof restoration services that breathe new life into your home. Our team of expert roofers is dedicated to providing quality workmanship and exceptional customer service every time.",
    img("Screenshot+2026-11-17+at+4.52.38-PM-1920w.png"),
    "What is Residential Roof Restoration and The Process?",
    [
        "Residential roof restoration is a comprehensive process that involves the repair, cleaning, and re-coating of a roof. It is a proactive maintenance strategy designed to extend the lifespan of your roof, improve its appearance, and enhance its performance. Over time, roofs can deteriorate due to weather conditions, aging, and other factors. This can lead to leaks, energy inefficiency, and an unattractive appearance. Roof restoration addresses these issues, restoring your roof to its original condition or even better.",
        "At ACE, our roof restoration process begins with a thorough inspection to identify any potential problems. After this, we carry out necessary repairs, clean the roof to remove debris and algae, and then apply a protective coating. The importance of hiring skilled and experienced roofing professionals like our team cannot be overstated. We ensure that the job is done right the first time, saving you time and money in the long run. We also prioritize safety and adhere to all industry regulations, giving you peace of mind.",
    ],
    "The Benefits Of Having A Roof Restoration Service",
    [
        ("Extended Roof Life", "Our expert roof restoration services at ACE revitalize your roof, repairing damages and reinforcing weak sections, effectively prolonging its service life and delaying the need for a full replacement."),
        ("Improved Energy Efficiency", "The improved thermal efficiency from roof restoration can lower your home's interior temperature during hot seasons, leading to reduced energy consumption and substantial savings on your energy bills."),
        ("Enhanced Curb Appeal", "We will roll up our sleeves to transform your roof and give your home a refreshed, attractive look. This can drastically help in increasing your home's value and make it more attractive to potential buyers."),
        ("Preventative Maintenance", "During regular roof restoration, your roofing contractor should be able to identify and rectify minor issues before they escalate into major problems. This proactive approach can save you from unexpected repair costs."),
    ],
    "Why ACE for Residential Roof Restoration Service?",
    [
        "Choosing ACE for your residential roof restoration needs means choosing a roofing company with a track record of excellence. Currently serving homeowners in the Dallas-Fort Worth, Texas area, our team is highly skilled and experienced, ensuring that your roof restoration project is handled with the utmost care and attention to detail. We use top-quality materials and utilize the latest techniques, providing you with a roof that not only looks great but performs exceptionally as well.",
        "We understand that roof restoration is a significant investment, and we are here to guide you through the process, answering any questions you might have and providing regular updates on our progress. Give your roof the care it deserves with ACE's residential roof restoration services. Contact us today for a free roof inspection and consultation and let our team restore your roof to its optimal condition.",
    ],
    IMG_RESTORE,
)

service_page(
    "our-services/residential-roofing/storm-damage-repair/",
    "Residential Storm Damage Repair | ACE | Dallas, Fort Worth TX",
    "ACE: Expert storm damage repair & insurance claim assistance in Dallas-Fort Worth, Texas area.",
    "Storm Damage Repair",
    "At ACE, we offer robust and comprehensive residential storm damage repair services that restore the integrity of your home and ensure your peace of mind.",
    img("Roof+Replacements-1920w.jpg"),
    "What is Residential Storm Damage Repair and The Process?",
    [
        "Residential storm damage repair requires meticulous assessment and repairs of roof damages incurred by a home during severe weather conditions. This often includes hail, wind, rain, or snow damage that can compromise the aesthetic appeal and structural integrity of a home, particularly the roof. It is an essential residential roofing service that ensures the safety of your family and the longevity of your property.",
        "If the storm left your roof open to the weather, we start with emergency tarping to stop more water from getting in. Call or text any time; storm and leak service is available 24/7. Our storm damage repair process then begins with a thorough inspection of your property to identify all areas affected by the storm. We then prepare a detailed report outlining the necessary repairs that can be used for proper documentation and filing for insurance claims. Our skilled and experienced roofers then set to work, using top-quality materials and modern techniques to ensure a durable repair job. While there are many roofing contractors in the Dallas-Fort Worth, Texas area, it is important to choose a team like ACE that carries tremendous experience and expertise for the job. A less experienced team may miss subtle signs of damage, leading to leaks, mold growth, or even structural instability over time.",
    ],
    "The Benefits Of Having A Storm Damage Repair Service",
    [
        ("Preventing Further Damage", "Timely repair of storm damage is crucial in preventing further deterioration of your home. If left unattended, small issues can escalate into major problems, leading to more costly repairs down the line. A professional service ensures all damages are promptly addressed, saving you from potential financial burdens."),
        ("Ensuring Safety", "The safety of your family is paramount. Damages caused by storms can compromise the structural integrity of your home, posing potential hazards. A professional storm damage repair service identifies and rectifies these issues, ensuring your living environment remains safe and secure."),
        ("Maintaining Home Value", "Your home is a significant investment. Regular maintenance, especially after a storm, is essential in preserving its value. By fixing storm-induced damages promptly and professionally, you ensure the longevity of your property, thereby maintaining its market value in the long run."),
        ("Insurance Documentation", "Insurance claims can be confusing. We give you a written report with photos of the damage to send to your insurance company, and we meet your adjuster at the inspection to show them what we found. Your insurer decides what the policy covers."),
    ],
    "Why ACE for Residential Storm Damage Repair?",
    [
        "In the wake of a storm, you need a reliable, professional team on your side - and that's where ACE comes in. We understand the intricacies of storm damage and how to effectively combat it. We take pride in our meticulous attention to detail, ensuring no issue goes unnoticed and unaddressed.",
        "We are not just roofers; we are your partners in maintaining a safe and secure home. We work closely with you, keeping you informed every step of the way and ensuring our work aligns with your expectations. Don't let storm damage compromise your home or your safety. Contact ACE today for a comprehensive residential storm damage repair service that you can trust. We also offer free roof inspections upon request.",
    ],
    IMG_STORM,
)



# --------------------------------------------------------------------------
# MAINTENANCE + EXTERIOR SERVICE PAGES
# --------------------------------------------------------------------------
def simple_service(path, title, meta, h1, intro, hero, eyebrow, lead_h, lead, list_h, items, extra_h, extra, faq, related, service_type):
    h1 = html.unescape(h1)

    def body(r):
        li = "".join(f'<div class="benefit"><h3>{t}</h3><p>{d}</p></div>' for t, d in items)
        faq_html = "".join(
            f'<details{" open" if i == 0 else ""}><summary>{q}</summary><div class="faq__body"><p>{a}</p></div></details>'
            for i, (q, a) in enumerate(faq)
        )
        return f"""{page_hero(r, h1, intro, hero, alt=f"{h1} by ACE Roofing & Construction")}
<section class="section">
  <div class="container split split--top">
    <div class="prose">
      <span class="eyebrow">{eyebrow}</span>
      <h2>{lead_h}</h2>
      {"".join(f"<p>{x}</p>" for x in lead)}
      <p><a class="btn" href="tel:{PHONE}">Call {PHONE_DISPLAY}</a> <a class="btn btn--dark" href="{SMS}">Text Us A Photo</a></p>
    </div>
    <div>{inspection_form("h3")}</div>
  </div>
</section>
<section class="section section--light">
  <div class="container">
    <div class="section-title center">
      <img class="spade-divider" src="{SPADE_GOLD}" alt="" width="70" height="72">
      <h2>{list_h}</h2>
    </div>
    <div class="benefits benefits--3">{li}</div>
  </div>
</section>
<section class="section">
  <div class="container narrow prose">
    <h2>{extra_h}</h2>
    {"".join(f"<p>{x}</p>" for x in extra)}
    <h2>Common Questions</h2>
    <div class="faq">{faq_html}</div>
  </div>
</section>
<section class="section section--light">
  <div class="container">
    <div class="section-title center"><h2>More Services</h2></div>
    {cards(r, related)}
  </div>
</section>
{cta_band(r)}"""

    page(
        path, title, meta, body,
        crumbs=[("Our Services", "our-services/"), (h1.split(" in ")[0], path)],
        extra_schema=[
            {
                "@type": "Service",
                "name": h1.split(" in ")[0],
                "serviceType": service_type,
                "description": meta,
                "provider": {"@id": BUSINESS_ID},
                "areaServed": [{"@type": "AdministrativeArea", "name": f"{c} County, TX"} for c in COUNTIES],
                "url": canonical_for(path),
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}}
                    for q, a in faq
                ],
            },
        ],
    )


simple_service(
    "our-services/roof-maintenance/",
    "Roof Maintenance & Annual Roof Tune-Up in DFW | ACE Roofing & Construction",
    "Annual Roof Tune-Up, leak repair, pipe jack and vent boot replacement, missing shingles and flashing repair across Dallas-Fort Worth. No job too small.",
    "Roof Maintenance &amp; Small Repairs in Dallas-Fort Worth",
    "A small fix today can save you a whole roof later. Annual tune-ups, leaks, pipe jacks, vents, flashing and missing shingles. No job too small.",
    IMG_REPAIR,
    "No Job Too Small",
    "Most Roof Problems Start Small",
    [
        "Most leaks we find don&rsquo;t come from the shingles at all. They come from small parts that wear out: a cracked rubber pipe jack, a split vent boot, a loose piece of flashing at a chimney or wall, or a few shingles that blew off in the last storm. Those are quick, affordable repairs, and fixing them early keeps water out of your decking, insulation and ceilings.",
        "A lot of roofing companies don&rsquo;t want small jobs. We do. Whether you need one pipe jack replaced or a full check-up on a big custom home, you get the same honest inspection and photos of everything we find.",
    ],
    "What We Fix",
    [
        ("&#9733; Annual Roof Tune-Up", "A yearly check-up of your whole roof: we inspect every slope, reseal exposed nail heads and flashing where needed, and send you a photo report."),
        ("Roof Leak Repair", "We trace the leak to its source, fix it and check the decking and attic for water damage."),
        ("Pipe Jack / Vent Boot Replacement", "The rubber collars around plumbing vents crack in the Texas sun and are one of the most common causes of leaks."),
        ("Missing Or Blown-Off Shingles", "We replace missing or creased shingles and match them as closely as possible to your roof."),
        ("Chimney &amp; Wall Flashing Repair", "We reseal or replace loose, rusted or pulled-back flashing where the roof meets a chimney or wall."),
        ("Roof Vent Replacement", "Cracked, dented or hail-damaged roof vents replaced to keep water out and your attic breathing."),
    ],
    "The Annual Roof Tune-Up",
    [
        "North Texas heat, hail and wind wear a roof down a little every year. Our Annual Roof Tune-Up is a once-a-year visit to catch that wear early. We walk every slope, check shingles, ridge caps, pipe jacks, vents, flashing, valleys, gutters and skylights, reseal the spots that need it, and send you a photo report of your roof&rsquo;s condition.",
        "The report also gives you a record of your roof&rsquo;s condition year to year, which is useful if you ever need to file a storm claim or sell your home. Many homeowners schedule it in late winter, before hail season starts.",
        "<strong>Not sure what you need? <a href=\"" + SMS + "\">Text us a photo</a> and we&rsquo;ll take a look.</strong>",
    ],
    [
        ("How much does a small roof repair cost?", "It depends on the repair, the roof&rsquo;s height and pitch and the materials. Many small repairs, like a pipe jack or a few shingles, are done in one short visit. We always give you the price before we start."),
        ("Do you really do small jobs?", "Yes. Small repairs and maintenance are a big part of what we do. No job is too small."),
        ("How often should I have my roof checked?", "Once a year, and after any hail storm or high winds. Our Annual Roof Tune-Up covers the yearly check."),
    ],
    ["repair", "storm", "gutters"],
    "Roof maintenance",
)

simple_service(
    "our-services/gutters/",
    "Gutter Installation, Repair & Cleaning in DFW | ACE Roofing & Construction",
    "Gutter installation, repair and cleaning for homes across Dallas-Fort Worth. Family-owned in Denton County. Free estimates. Call or text (214) 885-6849.",
    "Gutters in Dallas-Fort Worth",
    "Gutter installation, repair and cleaning from the same family-owned company that takes care of your roof.",
    IMG_GUTTER,
    "Gutters",
    "Gutters Protect More Than Your Roof",
    [
        "Gutters carry thousands of gallons of water off your roof every year. When they clog, sag or come loose, that water spills over the edge, soaks your fascia boards, stains your siding and pools against your foundation, which is a real problem in North Texas clay soil.",
        "Because we work on roofs every day, we look at your gutters as part of the whole system: the drip edge, the fascia, the downspouts and where the water goes once it hits the ground.",
    ],
    "Gutter Services",
    [
        ("Gutter Installation", "New seamless gutters and downspouts sized for your roof, in colors that match your home."),
        ("Gutter Repair", "Re-hanging sagging sections, sealing leaking seams and corners, and replacing damaged pieces."),
        ("Gutter Cleaning", "Clearing leaves and debris from gutters and downspouts and flushing them so they drain freely."),
        ("Hail-Damaged Gutters", "Dented gutters and downspouts are often part of a hail claim. We document them with the roof."),
        ("Downspouts &amp; Drainage", "Adding or moving downspouts and extensions to carry water away from your foundation."),
        ("Fascia &amp; Drip Edge", "Replacing rotted fascia boards and missing drip edge behind the gutters."),
    ],
    "When To Call Us",
    [
        "Call us if water spills over your gutters in heavy rain, if sections are sagging or pulling away from the house, if you see peeling paint or rot on the boards behind the gutters, or if your gutters were dented in a hail storm.",
    ],
    [
        ("How often should gutters be cleaned?", "Most homes need it at least once or twice a year, more often with large trees nearby. Late fall, after the leaves drop, is a good time."),
        ("Are dented gutters covered by insurance?", "Hail-dented gutters are sometimes part of a storm claim. Your insurer decides what your policy covers; we can document the damage along with your roof."),
        ("Do you clean gutters on two-story homes?", "Yes. We have the ladders and safety equipment for one- and two-story homes."),
    ],
    ["maintenance", "windows", "paint"],
    "Gutter installation, repair and cleaning",
)

simple_service(
    "our-services/window-screens-cleaning/",
    "Window Screens & Window Cleaning in DFW | ACE Roofing & Construction",
    "New window screens, screen repair and window cleaning for homes across Dallas-Fort Worth. Family-owned in Denton County. Call or text (214) 885-6849.",
    "Window Screens &amp; Window Cleaning in Dallas-Fort Worth",
    "New screens, screen repair and window cleaning, so your home looks finished inside and out.",
    img("Screenshot+2023-10-25+9.22.04+AM-1920w.png"),
    "Windows",
    "Clean Windows, Screens That Fit",
    [
        "Screens get torn by hail, bent by kids and pets, and faded by the Texas sun. We measure, build and install new screens, or repair the ones you have, so they fit right and keep bugs out.",
        "We also clean windows inside and out, which makes a big difference on larger homes with lots of glass. It pairs well with a roof tune-up or gutter cleaning, so you get the whole outside of the house done in one visit.",
    ],
    "Window Services",
    [
        ("New Window Screens", "Custom-measured screens for standard and odd-sized windows, in frame colors that match your home."),
        ("Screen Repair &amp; Rescreening", "Replacing torn or sagging screen mesh in your existing frames."),
        ("Hail-Damaged Screens", "Torn screens are a common sign of hail. We document them along with your roof after a storm."),
        ("Window Cleaning", "Interior and exterior glass, frames and sills cleaned by hand."),
        ("Screens For Larger Homes", "Two-story and high windows handled with the right ladders and safety equipment."),
        ("Bundle With Other Work", "Add screens or window cleaning to a roof, gutter or painting job and get it all done at once."),
    ],
    "After A Hail Storm",
    [
        "Torn or dented window screens are one of the easiest signs of hail to spot from the ground. If you see them, there is a good chance your roof was hit too. We can inspect the roof, gutters and screens together and give you one photo report.",
    ],
    [
        ("Can you make screens for odd-sized windows?", "Yes. We measure each window and build screens to fit."),
        ("Do you clean windows on two-story homes?", "Yes, inside and out, with the right equipment for high windows."),
        ("Can you replace screens after hail?", "Yes. Torn screens are often part of a hail claim, and we document them with the rest of the storm damage."),
    ],
    ["gutters", "paint", "maintenance"],
    "Window screens and window cleaning",
)

simple_service(
    "our-services/painting-staining/",
    "Exterior Painting & Staining in DFW | ACE Roofing & Construction",
    "Exterior painting, trim and wood staining for fences, decks and pergolas across Dallas-Fort Worth. Family-owned in Denton County. Call or text (214) 885-6849.",
    "Painting &amp; Staining in Dallas-Fort Worth",
    "Exterior painting, trim, and wood staining for fences, decks and pergolas, from a family that knows how a house goes together.",
    img("08-1920w.jpg"),
    "Paint &amp; Stain",
    "Protect The Wood, Refresh The Look",
    [
        "Paint and stain do more than look good. In the North Texas sun, bare or peeling wood dries out, cracks and rots. A good coat of paint or stain seals it and adds years to your trim, fascia, fences and decks.",
        "Our family has been in construction since 2016, including years of drywall and interior repair, so we prep the surface right: scraping, sanding, caulking and replacing rotted boards before any paint goes on.",
    ],
    "Painting &amp; Staining Services",
    [
        ("Exterior Painting", "Siding, trim, fascia, soffits, doors and shutters."),
        ("Trim &amp; Fascia", "Repainting trim and fascia, including after a roof or gutter job."),
        ("Fence Staining", "Cleaning and staining wood fences to protect them from sun and rain."),
        ("Deck &amp; Pergola Staining", "Sealing and staining decks, pergolas and patio covers."),
        ("Wood Repair Before Paint", "Replacing rotted boards and caulking gaps so the finish lasts."),
        ("Color Help", "We can help you pick colors that work with your roof and meet your HOA&rsquo;s rules."),
    ],
    "Pair It With Your Roof",
    [
        "A new roof is a great time to refresh the trim and fascia that frame it. We can schedule painting right after your roof or gutter work so the whole house looks finished.",
    ],
    [
        ("How long does exterior stain last in Texas?", "It depends on the product and how much sun the wood gets. Many fences and decks need re-staining every few years."),
        ("Do you replace rotted wood before painting?", "Yes. We replace soft or rotted boards first so the paint has something solid to hold on to."),
        ("Can you match my HOA colors?", "Yes. Send us your HOA&rsquo;s approved colors and we&rsquo;ll work from those."),
    ],
    ["gutters", "windows", "maintenance"],
    "Exterior painting and staining",
)


# --------------------------------------------------------------------------
# GALLERY
# --------------------------------------------------------------------------
def gallery_body(r):
    return f"""{page_hero(r, "Recent Roofing Projects in Dallas-Fort Worth", "At ACE, we take immense pride in the quality and precision of our work. Here are some of our most recent projects, each one showcasing our unwavering commitment to excellence in all types of roofing services.", img("08-1920w.jpg"), alt="Brick home with a new roof by ACE Roofing")}
<section class="section">
  <div class="container">
    {gallery_html(GALLERY, "gallery gallery--3")}
  </div>
</section>
<section class="section section--light">
  <div class="container narrow prose center">
    <h2>Roofing Work Across Dallas-Fort Worth</h2>
    <p>These photos come from homes we have worked on around the metroplex, including full roof replacements, storm damage repairs and roof restorations. Every project starts the same way: a free inspection, a clear explanation of what we found, and a written estimate before any work begins.</p>
    <p>On a replacement we remove the old roof down to the deck, replace any soft or rotten decking, and install new underlayment, flashing, ventilation and shingles. When the work is done, we clean up the job site and do a final walk-through with you.</p>
    <p>Want to see work near you? We serve <a href="{r}service-areas/">Denton County, Southlake, Flower Mound, Frisco, Prosper, McKinney and all of DFW</a>. <a href="{r}contact/">Contact us</a> to schedule a free roof inspection.</p>
  </div>
</section>
{cta_band(r)}"""


page(
    "gallery/",
    "Roofing Projects in Dallas-Fort Worth | ACE Roofing & Construction",
    "See recent roof replacement and roof repair projects completed by ACE Roofing for homeowners across Dallas-Fort Worth. Request your free roof inspection.",
    gallery_body,
    crumbs=[("Recent Projects", "gallery/")],
    page_type="CollectionPage",
)


# --------------------------------------------------------------------------
# CONTACT
# --------------------------------------------------------------------------
def contact_body(r):
    services = ["Free Roof Inspection", "Annual Roof Tune-Up", "Roof Leak / Small Repair", "Roof Replacement",
                "Storm & Hail Damage", "Insurance Claim", "Emergency Tarping", "Gutters", "Window Screens / Window Cleaning",
                "Painting & Staining", "Other"]
    opts = "".join(f"<option>{e(s)}</option>" for s in services)
    return f"""{page_hero(r, "Contact ACE Roofing & Construction", "Call, text or send us a message. When you call ACE, you talk to our family, not a call center.", img("Screenshot+2023-10-25+9.21.41+AM-1920w.png"), button=False, alt="Aerial view of a Dallas-Fort Worth home roof")}
<section class="section">
  <div class="container contact-grid">
    <aside class="contact-info">
      <h2>Talk To ACE</h2>
      <p>Free inspections, and 24/7 emergency storm and leak service. Not sure what you need? Text us a photo.</p>
      <ul>
        <li>{ICON_PHONE}<div><small>Call or Text</small><a href="tel:{PHONE}">{PHONE_DISPLAY}</a></div></li>
        {f'<li>{ICON_PIN}<div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>' if EMAIL else ""}
        <li>{ICON_PIN}<div><small>Service Area</small>Based in Denton County, serving all of Dallas-Fort Worth</div></li>
        <li>{ICON_CLOCK}<div><small>Hours</small>{hours_html()}</div></li>
      </ul>
      <a class="btn btn--block" href="tel:{PHONE}" style="margin-top:10px">Click To Call</a>
      <a class="btn btn--block btn--outline" href="{SMS}" style="margin-top:10px">Text Us A Photo</a>
      <p style="margin-top:24px">Happy with your roof? <a href="{GOOGLE_REVIEW}" target="_blank" rel="noopener" style="color:var(--gold)">Leave us a Google review</a>.</p>
      <p class="review-links">Read our reviews: {review_links()}</p>
      <div class="social" style="margin-top:16px">{social_links()}</div>
    </aside>
    <form class="form-card" data-contact-form novalidate>
      <h2>Let&rsquo;s Discuss Your Roofing Project With Us!</h2>
      <input type="hidden" name="_subject" value="New contact form message — aceroofingtx.com">
      <div class="form-grid">
        <div class="field full"><label for="c-name">Name</label><input id="c-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="c-phone">Phone #</label><input id="c-phone" type="tel" name="phone" autocomplete="tel" required></div>
        <div class="field"><label for="c-email">Email</label><input id="c-email" type="email" name="email" autocomplete="email" required></div>
        <div class="field full"><label for="c-service">Services</label><select id="c-service" name="service"><option value="">Select a service</option>{opts}</select></div>
        <div class="field full"><label for="c-msg">Message</label><textarea id="c-msg" name="message"></textarea></div>
        <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="full"><button class="btn btn--block" type="submit">Send Message</button></div>
      </div>
      <div class="form-status" role="status" aria-live="polite"></div>
    </form>
  </div>
</section>
<section class="section section--light">
  <div class="container split split--top">
    <div class="prose">
      <h2>What Happens After You Reach Out</h2>
      <ol>
        <li><strong>We call you back.</strong> A member of our team contacts you to ask about your roof and set a time that works for you.</li>
        <li><strong>Free roof inspection.</strong> We check the shingles, flashing, vents, gutters and attic where we can, and photograph anything we find.</li>
        <li><strong>A clear, written estimate.</strong> We walk you through the photos and explain whether a repair, restoration or replacement makes the most sense.</li>
        <li><strong>Insurance documentation if you need it.</strong> For storm damage, we give you a report you can send to your insurance company, and we meet your adjuster at the inspection.</li>
      </ol>
      <p>For a leak or storm damage that can&rsquo;t wait, call or text <a href="tel:{PHONE}">{PHONE_DISPLAY}</a>. Emergency storm and leak service is available 24/7.</p>
    </div>
    <div class="prose" id="service-areas">
      <h2>Areas We Serve</h2>
      <p>We&rsquo;re based in Denton County and work on homes throughout Dallas-Fort Worth, including:</p>
      <ul class="areas" style="justify-content:flex-start">{"".join(f"<li>{area_link(r, c)}, TX</li>" for c in PRIORITY_AREAS)}</ul>
      <p class="areas-also">Also serving {", ".join(e(c) for c in ALSO_SERVING)}.</p>
      <p>If your city isn&rsquo;t listed, call us anyway. If you&rsquo;re in the DFW area, we&rsquo;ll most likely come to you. <a href="{r}service-areas/">See all service areas &rarr;</a></p>
    </div>
  </div>
</section>"""


page(
    "contact/",
    "Contact Us | Free Roof Inspection | ACE Roofing & Construction",
    "Call or text (214) 885-6849 or request a free roof inspection online. Family-owned roofer in Denton County serving all of DFW. 24/7 storm & leak service.",
    contact_body,
    crumbs=[("Contact Us", "contact/")],
    page_type="ContactPage",
)


# --------------------------------------------------------------------------
# SERVICE AREAS (city pages)
# --------------------------------------------------------------------------
CITY = {
    "Dallas": {
        "title": "Roofing Contractor in Dallas, TX | ACE Roofing & Construction",
        "meta": "Roof repair, roof replacement and hail damage repair in Dallas, TX. Free roof inspections, insurance claim documentation, 24/7 emergency service.",
        "hero": img("Screenshot+2023-10-25+9.18.25+AM-1920w.png"),
        "intro": "ACE Roofing &amp; Construction repairs, maintains and replaces roofs for homeowners across Dallas, from older homes near the lakes to newer builds in Far North Dallas.",
        "local_h": "Roofing For Dallas Homes Of Every Age",
        "local": [
            "Dallas has some of the most varied housing in North Texas. Older neighborhoods such as Lakewood, Oak Cliff and the M Streets have homes that are decades old, often with steep roof lines, older decking and several layers of past repairs. Newer areas in Far North Dallas and Lake Highlands are more likely to have builder-grade shingles that are reaching the end of their life. We look at both the roof covering and what is underneath it, so you get an honest picture of whether a repair will hold or a replacement is the better spend.",
            "Like the rest of the metroplex, Dallas gets most of its hail between March and June, and strong straight-line winds can hit any time a line of storms comes through. After a storm, many homeowners don&rsquo;t know they have damage until a leak shows up months later. A free inspection after any hail storm is the easiest way to find damage while it is still covered by your insurance policy.",
            "Long Texas summers matter too. Heat and sun dry out shingles and sealants, and an attic that doesn&rsquo;t vent well can make a roof age faster. When we replace a roof in Dallas, we check intake and exhaust ventilation so the new roof lasts as long as it should.",
        ],
        "faq": [
            ("How fast can you inspect my roof in Dallas?", "We offer free roof inspections anywhere in Dallas. For active leaks or storm damage, call us any time. Emergency service is available 24/7."),
            ("Do I need a permit to replace my roof in Dallas?", "A full roof replacement usually needs a city permit. We take care of the permit when one is required, so you don&rsquo;t have to deal with the city yourself."),
            ("Will my insurance pay for a new roof after hail?", "It depends on your policy and on what the adjuster finds. We document all of the damage with photos and a written report you can send to your insurance company, and we can meet the adjuster at your home."),
        ],
        "nearby": ["Plano", "Irving", "Fort Worth"],
    },
    "Fort Worth": {
        "title": "Roofing Contractor in Fort Worth, TX | ACE Roofing & Construction",
        "meta": "Fort Worth roof repair, roof replacement and storm damage repair. Free roof inspections, documented reports for insurance, 24/7 emergency service.",
        "hero": img("Screenshot+2023-10-25+9.21.41+AM-1920w.png"),
        "intro": "ACE Roofing &amp; Construction provides free roof inspections, repairs, tune-ups and full replacements for homes throughout Fort Worth and Tarrant County.",
        "local_h": "Roofing Built For Fort Worth Weather",
        "local": [
            "Fort Worth sits on the western side of the metroplex, and storms that build out west often hit here first. Spring brings hail and high winds, and summer brings long stretches of triple-digit heat. Both are hard on asphalt shingles. We see a lot of roofs in Fort Worth with lifted or creased shingles from wind, bruised shingles from hail, and flashing that has pulled away around chimneys and walls.",
            "Fort Worth&rsquo;s neighborhoods range from historic homes near the Cultural District and Fairmount to fast-growing subdivisions in the north near Alliance and in the south and west. Older homes may need decking repairs and careful flashing work. Some historic districts also have rules about how a home&rsquo;s exterior can change, so check with the city before choosing a different roofing material. Newer homes often need their first full replacement after a major hail storm. We handle both, and we tell you plainly which one your roof needs.",
            "Not every roof problem needs a new roof. Many leaks in Fort Worth come from worn pipe jacks, vent boots and flashing, which are quick repairs. Our Annual Roof Tune-Up catches those early.",
        ],
        "faq": [
            ("Do you serve all of Fort Worth?", "Yes. We work throughout Fort Worth and nearby Tarrant County communities. Call us if you&rsquo;re not sure whether we cover your area."),
            ("How do I know if hail damaged my roof?", "Hail damage is often hard to see from the ground. Look for dents on gutters, vents and outdoor equipment, and for shingle granules collecting at your downspouts. Then schedule a free inspection so we can check the roof up close."),
            ("Can you help with my insurance claim?", "We photograph and document all of the damage and give you a written report to send to your insurance company. We can also meet your adjuster at the property to show them what we found."),
        ],
        "nearby": ["Southlake", "Colleyville", "Dallas"],
    },
    "Plano": {
        "title": "Roofing Contractor in Plano, TX | ACE Roofing & Construction",
        "meta": "Plano roof replacement, roof repair and hail damage repair. Free roof inspections, HOA-friendly material choices, insurance documentation, 24/7 service.",
        "hero": img("Screenshot+2023-10-25+9.22.04+AM-1920w.png"),
        "intro": "ACE Roofing &amp; Construction helps Plano homeowners repair, maintain and replace their roofs, starting with a free inspection.",
        "local_h": "Roofing For Plano Homes And Neighborhoods",
        "local": [
            "Much of Plano was built in the 1970s, 80s and 90s. Many of those homes are now on their second or third roof, and a lot of them have been through more than one major hail storm. When we inspect a Plano roof, we look at the shingles and also at the decking, flashing and attic ventilation, which often date back to the original build.",
            "Many Plano neighborhoods have a homeowners association with rules about shingle style and color. Before a replacement, we help you choose a product that meets your HOA&rsquo;s guidelines and give you the product details you need to submit for approval.",
            "Plano gets the same spring hail and summer heat as the rest of North Texas. If a storm has moved through your area, a free inspection is the fastest way to know whether you have damage worth reporting to your insurance company.",
        ],
        "faq": [
            ("Can you help with my HOA approval?", "Yes. We can give you the shingle manufacturer, style and color details your HOA asks for, and help you choose a product that fits their rules."),
            ("How long does a roof replacement take in Plano?", "Most single-family homes are finished in one to two days once materials arrive, depending on the size of the roof, the weather and how much decking needs to be replaced."),
            ("Do you offer emergency roof repair in Plano?", "Yes. If you have an active leak or storm damage, call us any time. Emergency service is available 24/7, and we can tarp a damaged roof to prevent more water damage."),
        ],
        "nearby": ["Allen", "Frisco", "Parker"],
    },
    "Frisco": {
        "title": "Roofing Contractor in Frisco, TX | ACE Roofing & Construction",
        "meta": "Frisco roof repair, roof replacement and hail damage repair. Free roof inspections, HOA-friendly shingles, insurance claim documentation, 24/7 service.",
        "hero": img("Screenshot+2026-11-17+at+4.52.27-PM-1920w.png"),
        "intro": "ACE Roofing &amp; Construction inspects, repairs and replaces roofs on homes across Frisco, with free inspections and 24/7 storm and leak service.",
        "local_h": "Roofing For Frisco&rsquo;s Newer Homes",
        "local": [
            "Frisco has grown fast over the last two decades, so most of its homes are relatively new. That doesn&rsquo;t mean their roofs are trouble-free. Builder-grade shingles on many newer homes aren&rsquo;t made to stand up to repeated North Texas hail, and after a big storm, whole neighborhoods can need repairs or replacements at once.",
            "Most Frisco subdivisions have an HOA with rules about roofing materials and colors. We help you pick shingles that meet your HOA&rsquo;s requirements, including impact-resistant options that hold up better to hail, and we give you the product details for your approval request.",
            "Newer homes also tend to have complex roof lines with many valleys, hips and transitions. Those areas need careful flashing work, so we pay close attention to them on every repair and replacement.",
        ],
        "faq": [
            ("Are impact-resistant shingles worth it in Frisco?", "For many Frisco homeowners, yes. Impact-resistant shingles are designed to better withstand hail, and some insurance companies offer a discount for them. Ask your insurance agent what discount, if any, applies to your policy."),
            ("My home is only a few years old. Can it still have hail damage?", "Yes. Hail can bruise or crack shingles on a roof of any age. If there has been a hail storm in your area, a free inspection will tell you whether your roof was damaged."),
            ("Do you work with HOAs in Frisco?", "Yes. We help you choose materials that meet your HOA&rsquo;s guidelines and give you the product information you need to submit for approval."),
        ],
        "nearby": ["Prosper", "McKinney", "Plano"],
    },
}


HEROES = [img("Screenshot+2023-10-25+9.18.25+AM-1920w.png"), img("Screenshot+2023-10-25+9.21.41+AM-1920w.png"),
          img("Screenshot+2023-10-25+9.22.04+AM-1920w.png"), img("Screenshot+2026-11-17+at+4.52.27-PM-1920w.png"),
          img("Screenshot+2023-10-25+9.18.20+AM-1920w.png"), img("08-1920w.jpg")]

FAQ_POOL = {
    "tuneup": ("Do you do small repairs and tune-ups, or only full roofs?", "Both. Leaks, pipe jacks, vent boots, missing shingles, flashing and our Annual Roof Tune-Up are a big part of what we do. No job is too small. Not sure what you need? Text us a photo."),
    "insurance": ("Can you help with my insurance claim?", "We photograph and document the damage and give you a written report to send to your insurance company, and we meet your adjuster at the inspection to show them what we found. Your insurer decides what your policy covers."),
    "hoa": ("Can you help with my HOA approval?", "Yes. We give you the manufacturer, style and color details your HOA asks for and help you choose a roof that meets its guidelines."),
    "class4": ("Are Class 4 impact-resistant shingles worth it?", "For many North Texas homes, yes. They are designed to stand up better to hail, and some insurance companies offer a discount for them. Ask your insurance agent what discount, if any, applies to your policy."),
    "materials": ("What kinds of roofs do you install?", "Architectural and designer shingles, Class 4 impact-resistant shingles, standing seam metal, stone-coated steel, concrete and clay tile, and slate and synthetic slate. We are CertainTeed and IKO certified."),
    "emergency": ("Do you offer emergency roof repair?", "Yes. For an active leak or storm damage, call or text any time. Emergency storm and leak service is available 24/7, and we can tarp the roof to stop more water from getting in."),
    "warranty": ("Do you warranty your work?", "Yes. Our workmanship is covered for 5 years, on top of the manufacturer's warranty on the materials."),
}


def _city(title_city, intro, local_h, local, faq_city, pool, nearby, hero_i, meta_extra):
    return {
        "title": f"Roofing Contractor in {title_city}, TX | ACE Roofing & Construction",
        "meta": f"Roofer in {title_city}, TX: roof tune-ups, leak repair, roof replacement and hail damage, {meta_extra}. Family-owned, free inspections, 24/7 storm service.",
        "hero": HEROES[hero_i % len(HEROES)],
        "intro": intro,
        "local_h": local_h,
        "local": local,
        "faq": [faq_city] + [FAQ_POOL[k] for k in pool],
        "nearby": nearby,
    }


CITY.update({
    "Denton": _city(
        "Denton",
        "Denton is home for ACE Roofing &amp; Construction. We repair, maintain and replace roofs across the city and the rest of Denton County.",
        "Our Home Base In Denton County",
        [
            "ACE is a family-owned company based in Denton County, so Denton jobs are close to home for us. We work on everything from older homes near the downtown square and the university neighborhoods to newer subdivisions on the edges of town and the larger homes south toward Argyle and Flower Mound.",
            "Older Denton homes often have aging decking, several layers of past repairs and pipe jacks and flashing that are well past their prime. Newer homes tend to have builder-grade shingles that don&rsquo;t hold up well to repeated North Texas hail. Either way, we start with an honest inspection and photos, and we only recommend a replacement when a repair won&rsquo;t hold.",
        ],
        ("How quickly can you get to my Denton home?", "Denton is our home base, so we can usually get to you quickly. For an active leak or storm damage, call or text any time; emergency service is available 24/7."),
        ["tuneup", "insurance"],
        ["Argyle", "Highland Village", "Flower Mound"], 0,
        "gutters and painting"),
    "Southlake": _city(
        "Southlake",
        "Roof replacement, repairs and maintenance for Southlake&rsquo;s larger custom homes, including metal, tile and slate roofs.",
        "Roofing For Southlake&rsquo;s Custom Homes",
        [
            "Southlake is known for large custom homes, and the roofs that come with them are often anything but simple: steep pitches, lots of valleys and hips, turrets, dormers and premium materials like slate, synthetic slate, tile and standing seam metal. Those roofs need a contractor who is comfortable with complex flashing and high-end materials, not just a crew that tears off and re-shingles.",
            "Hail is the biggest threat to Southlake roofs, and a big storm can damage a whole neighborhood at once. After a storm we inspect every slope, document the damage with photos and meet your adjuster on the roof. Between storms, our Annual Roof Tune-Up keeps an expensive roof sealed and in good shape.",
        ],
        ("Do you work on slate, tile and metal roofs in Southlake?", "Yes. We install and repair slate and synthetic slate, concrete and clay tile, standing seam metal and stone-coated steel, as well as architectural and designer shingles."),
        ["class4", "insurance"],
        ["Colleyville", "Flower Mound", "Argyle"], 1,
        "slate, tile and metal"),
    "Colleyville": _city(
        "Colleyville",
        "Roof repairs, tune-ups and replacements for Colleyville homes, plus gutter cleaning for those big mature trees.",
        "Roofing For Colleyville&rsquo;s Large Lots",
        [
            "Colleyville homes tend to sit on large lots with mature trees, and those trees are great for shade but hard on roofs and gutters. Leaves and branches clog gutters and valleys, hold moisture against shingles and can scrape or puncture a roof in high winds. We clean gutters, clear valleys and check for limb damage as part of our maintenance visits.",
            "Many Colleyville homes are large custom builds from the last few decades with complex roof lines and premium materials. Whether you need a few shingles and a pipe jack replaced or a full replacement in designer shingles, metal or tile, we start with a free inspection and photos of everything we find.",
        ],
        ("Can you clean my gutters while you check the roof?", "Yes. Gutter cleaning pairs well with our Annual Roof Tune-Up, especially on lots with big trees."),
        ["materials", "insurance"],
        ["Southlake", "Grapevine", "Keller"], 2,
        "gutters and tile"),
    "Flower Mound": _city(
        "Flower Mound",
        "Roof replacement, repairs and tune-ups for Flower Mound homes, from established neighborhoods to newer custom builds.",
        "Roofing Across Flower Mound",
        [
            "Flower Mound has a wide mix of homes: established neighborhoods built in the 1980s and 1990s, newer communities and plenty of large custom homes on bigger lots. Many of the older homes are on their second roof, and a lot of them have been through more than one major hail storm. When we inspect, we look at the shingles and also at the decking, flashing and attic ventilation, which often date back to the original build.",
            "Most Flower Mound neighborhoods have an HOA with rules about shingle style and color. Before a replacement, we help you pick a product that fits those rules, including Class 4 impact-resistant shingles that hold up better to hail.",
        ],
        ("My roof is 15 to 20 years old. Should I repair or replace?", "It depends on how worn the shingles are and how widespread any damage is. We give you an honest answer with photos. If a repair will hold, we&rsquo;ll tell you."),
        ["hoa", "class4"],
        ["Highland Village", "Argyle", "Southlake"], 3,
        "HOA-friendly shingles"),
    "Highland Village": _city(
        "Highland Village",
        "Roof repairs, tune-ups and replacements for Highland Village homes near Lewisville Lake.",
        "Roofing For Highland Village Homes",
        [
            "Highland Village sits along Lewisville Lake, and storms rolling across the lake can bring strong winds along with hail. We see a lot of lifted and creased shingles, loose ridge caps and flashing that has pulled away on homes here, along with the usual hail damage.",
            "Many Highland Village homes were built in the 1980s, 1990s and 2000s and are due for their first or second replacement. Others just need maintenance: pipe jacks, vent boots and flashing wear out long before the shingles do. We fix the small things and tell you honestly when a full roof makes more sense.",
        ],
        ("Do you handle wind damage as well as hail?", "Yes. Wind can lift, crease or tear off shingles and ridge caps. We repair wind damage and document it for your insurance company if you file a claim."),
        ["tuneup", "hoa"],
        ["Flower Mound", "Lewisville", "Denton"], 4,
        "wind damage"),
    "Argyle": _city(
        "Argyle",
        "Roofing for Argyle&rsquo;s acreage homes and newer communities, close to our Denton County home base.",
        "Roofing For Argyle&rsquo;s Larger Homes",
        [
            "Argyle mixes country lots and acreage homes with newer master-planned neighborhoods. Bigger homes on open lots catch the full force of North Texas wind and hail, and many have large, complex roofs with long valleys and high pitches.",
            "Argyle is right next door to our Denton County home base, so we can get to you quickly for repairs, tune-ups and storm inspections. We install architectural and designer shingles, Class 4 impact-resistant shingles, standing seam metal and stone-coated steel, and we&rsquo;ll help you choose what fits your home and budget.",
        ],
        ("Do you install metal roofs in Argyle?", "Yes. We install standing seam metal and stone-coated steel, which are popular on larger homes, barns and shops."),
        ["class4", "warranty"],
        ["Northlake", "Flower Mound", "Denton"], 5,
        "metal and Class 4 shingles"),
    "Northlake": _city(
        "Northlake",
        "Roof repairs, maintenance and replacements for Northlake&rsquo;s fast-growing neighborhoods along I-35W.",
        "Roofing For Northlake&rsquo;s Newer Homes",
        [
            "Northlake has grown quickly, and most of its homes are new. New doesn&rsquo;t mean trouble-free: builder-grade shingles often aren&rsquo;t made to stand up to repeated North Texas hail, and installation shortcuts on new builds can show up as leaks around pipe jacks, vents and wall flashing in the first few years.",
            "If you have a newer home, our Annual Roof Tune-Up is an inexpensive way to catch those problems early. After a hail storm, we inspect every slope and document any damage for your insurance company.",
        ],
        ("My home is only a few years old. Can it still need roof work?", "Yes. Hail can damage a roof of any age, and we often find small installation problems on newer homes, like loose flashing or poorly sealed pipe jacks."),
        ["hoa", "insurance"],
        ["Argyle", "Justin", "Denton"], 0,
        "new-home roof checks"),
    "Justin": _city(
        "Justin",
        "Roofing for Justin homes, from country properties to new subdivisions, from a family-owned Denton County company.",
        "Roofing In Justin",
        [
            "Justin has a small-town feel, with older homes, country properties and fast-growing new subdivisions. We work on all of them, from a pipe jack replacement on a farmhouse to a full replacement on a new two-story home.",
            "Homes on open land take the full force of storms coming in from the west. After hail or high winds we inspect the roof, gutters, vents and screens, photograph the damage and meet your adjuster. If your roof is open to the weather, we tarp it the same day.",
        ],
        ("Do you work on shops and barns in Justin?", "We focus on homes, but we can look at roofs on detached garages, shops and barns on residential properties. Call or text us with a photo."),
        ["emergency", "materials"],
        ["Northlake", "Argyle", "Fort Worth"], 1,
        "storm tarping"),
    "Prosper": _city(
        "Prosper",
        "Roof replacement, repairs and tune-ups for Prosper&rsquo;s larger homes and master-planned communities.",
        "Roofing For Prosper&rsquo;s Larger Homes",
        [
            "Prosper is full of large, newer homes in master-planned communities like Windsong Ranch and Star Trail, many with complex roof lines, multiple stories and premium finishes. Those roofs have a lot of valleys, hips and wall transitions, and that is where leaks usually start.",
            "Most Prosper neighborhoods have an HOA with specific rules about roofing materials and colors. We help you choose a roof that meets those rules, including designer and Class 4 impact-resistant shingles, and we give you the product details for your approval request.",
        ],
        ("Do you work with Prosper HOAs?", "Yes. We help you choose a roof that meets your HOA&rsquo;s guidelines and give you the product information to submit for approval."),
        ["class4", "insurance"],
        ["Celina", "Frisco", "McKinney"], 2,
        "HOA-friendly designer shingles"),
    "Celina": _city(
        "Celina",
        "Roof repairs, maintenance and replacements for Celina&rsquo;s new and growing neighborhoods.",
        "Roofing For Celina&rsquo;s Growing Neighborhoods",
        [
            "Celina is one of the fastest-growing cities in North Texas, with new communities like Light Farms and Mustang Lakes. Most homes here are new, which makes it a good time to keep an eye on the small things: pipe jacks, vent boots and wall flashing that weren&rsquo;t sealed well during construction.",
            "Open land north of the metroplex also means storms hit hard. After hail or high winds, we inspect the roof, gutters and screens, document the damage and meet your adjuster. If you are building or buying, ask us about upgrading to Class 4 impact-resistant shingles.",
        ],
        ("Can you inspect a new home I just bought in Celina?", "Yes. A roof inspection on a newer home can catch installation problems early, and our Annual Roof Tune-Up keeps it in good shape."),
        ["class4", "hoa"],
        ["Prosper", "McKinney", "Frisco"], 3,
        "new-home roof checks"),
    "McKinney": _city(
        "McKinney",
        "Roofing for McKinney homes, from historic houses near downtown to Stonebridge Ranch and Craig Ranch.",
        "Roofing For McKinney Homes Old And New",
        [
            "McKinney has some of the most varied homes in Collin County: historic houses near the downtown square, established neighborhoods like Stonebridge Ranch, and newer communities like Craig Ranch. Older homes often need careful decking and flashing work, while newer ones are more likely to need their first replacement after a big hail storm.",
            "Many McKinney neighborhoods have HOAs with rules about roofing materials. We help you choose shingles, metal or tile that meet those rules, and we give you an honest answer, with photos, about whether a repair will hold or a full roof is the better spend.",
        ],
        ("Do you work on older homes near downtown McKinney?", "Yes. Older homes often need decking repairs and careful flashing work. Some historic areas also have rules about exterior changes, so check with the city before changing your roofing material."),
        ["hoa", "insurance"],
        ["Allen", "Prosper", "Fairview"], 4,
        "HOA-friendly shingles"),
    "Allen": _city(
        "Allen",
        "Roof repairs, tune-ups and replacements for Allen homes in Twin Creeks, Star Creek and across the city.",
        "Roofing For Allen Neighborhoods",
        [
            "Much of Allen was built in the 1990s and 2000s, in neighborhoods like Twin Creeks and Star Creek. Many of those homes are on their first or second roof and have been through several hail storms, and their original pipe jacks, vents and flashing are often worn out.",
            "Allen homeowners call us for everything from a single leak to a full replacement. We start with a free inspection and photos, fix the small things when a repair will do, and help you pick an HOA-approved shingle when it is time for a new roof.",
        ],
        ("How long does a roof replacement take in Allen?", "Most single-family homes are finished in one to two days once materials arrive, depending on the size of the roof, the weather and how much decking needs to be replaced."),
        ["tuneup", "hoa"],
        ["McKinney", "Fairview", "Plano"], 5,
        "HOA-friendly shingles"),
    "Lucas": _city(
        "Lucas",
        "Roofing for Lucas&rsquo;s acreage estates and custom homes, including metal, tile and slate.",
        "Roofing For Lucas Estates",
        [
            "Lucas is known for large custom homes on acreage, with a country feel close to Lavon Lake. Big homes on open lots take the full force of North Texas wind and hail, and many have large, complex roofs in premium materials.",
            "We install and repair architectural and designer shingles, Class 4 impact-resistant shingles, standing seam metal, stone-coated steel, tile and slate. Whether you need a roof tune-up, a leak fixed on a detached garage or a full replacement on the main house, you get an honest inspection with photos.",
        ],
        ("Can you work on detached garages and guest houses too?", "Yes. We can inspect and repair roofs on detached garages, guest houses and other buildings on residential properties."),
        ["materials", "class4"],
        ["Parker", "Fairview", "Allen"], 0,
        "metal, tile and slate"),
    "Parker": _city(
        "Parker",
        "Roof repairs and replacements for Parker&rsquo;s large-lot homes and estates.",
        "Roofing For Parker&rsquo;s Large Homes",
        [
            "Parker is a mostly residential town of large lots and estate homes, best known for Southfork Ranch. Homes here are often big, with long ridgelines, complex valleys and premium roofing, and open lots mean storms hit them hard.",
            "We handle everything from small repairs and Annual Roof Tune-Ups to full replacements in designer shingles, metal, tile or slate. After a storm, we document the damage, meet your adjuster and tarp the roof if it is open to the weather.",
        ],
        ("Do you offer roof maintenance plans for larger homes?", "Our Annual Roof Tune-Up is a yearly visit where we inspect every slope, reseal where needed and send you a photo report. It is a good fit for larger homes with expensive roofs."),
        ["emergency", "warranty"],
        ["Lucas", "Allen", "Plano"], 1,
        "designer shingles and metal"),
    "Fairview": _city(
        "Fairview",
        "Roof repairs, tune-ups and replacements for Fairview homes, from large lots to Heritage Ranch.",
        "Roofing For Fairview Homes",
        [
            "Fairview mixes large-lot homes, newer neighborhoods and the Heritage Ranch community. We work on all of them, from replacing a cracked pipe jack or a few blown-off shingles to a full roof in designer shingles, metal or tile.",
            "We know a lot of Fairview homeowners want a roofer who shows up, explains things plainly and doesn&rsquo;t push. That&rsquo;s how we work: a free inspection, photos of everything we find, and a written estimate before any work starts.",
        ],
        ("Do you do small repairs in Fairview?", "Yes. No job is too small. Leaks, pipe jacks, vent boots, missing shingles and flashing repairs are a big part of what we do."),
        ["insurance", "hoa"],
        ["Allen", "Lucas", "McKinney"], 2,
        "small repairs"),
})


STEPS = [
    ("Free Inspection", "We inspect your roof at no cost and photograph everything we find."),
    ("Clear Recommendation", "We explain whether a repair, restoration or replacement makes the most sense, with a written estimate."),
    ("Insurance Documentation", "For storm damage, you get a written report and photos for your insurance company, and we meet your adjuster."),
    ("Quality Work &amp; Clean-Up", "We complete the work, clean up the job site and walk the finished roof with you. Backed by our 5-year workmanship warranty."),
]


def city_page(city):
    c = CITY[city]
    path = CITY_PAGES[city]

    def body(r):
        steps = "".join(f'<div class="benefit"><h3>{i + 1}. {t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS))
        faq = "".join(
            f'<details{" open" if i == 0 else ""}><summary>{q}</summary><div class="faq__body"><p>{a}</p></div></details>'
            for i, (q, a) in enumerate(c["faq"])
        )
        local = "".join(f"<p>{p}</p>" for p in c["local"])
        nearby = " &middot; ".join(f'<a href="{r}{CITY_PAGES[n]}">Roofing in {e(n)}</a>' if n in CITY_PAGES else e(n) for n in c["nearby"])
        return f"""{page_hero(r, f"Roofing Contractor in {city}, TX", html.unescape(c["intro"]), c["hero"], alt=f"Home roof in {city}, Texas")}
<section class="section">
  <div class="container split split--top">
    <div class="prose">
      <span class="eyebrow">{e(city)}, Texas</span>
      <h2>{c["local_h"]}</h2>
      {local}
      <p><a class="btn" href="tel:{PHONE}">Call {PHONE_DISPLAY}</a> <a class="btn btn--dark" href="{SMS}">Text Us A Photo</a></p>
    </div>
    <div>{inspection_form("h3")}</div>
  </div>
</section>
<section class="section section--light">
  <div class="container">
    <div class="section-title center">
      <img class="spade-divider" src="{SPADE_GOLD}" alt="" width="70" height="72">
      <h2>Roofing Services in {e(city)}</h2>
    </div>
    {cards(r, ["maintenance", "repair", "replace", "storm", "insurance", "gutters"])}
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-title center">
      <h2>How It Works</h2>
    </div>
    <div class="benefits">{steps}</div>
  </div>
</section>
<section class="section section--light">
  <div class="container">
    <div class="section-title center">
      <h2>{e(city)} Roofing Questions</h2>
    </div>
    <div class="faq">{faq}</div>
    <p class="center" style="margin-top:30px">Also serving nearby: {nearby} &middot; <a href="{r}service-areas/">All service areas</a></p>
  </div>
</section>
{cta_band(r, f"Schedule A Free Roof Inspection in {e(city)}")}"""

    page(
        path, c["title"], c["meta"], body,
        crumbs=[("Service Areas", "service-areas/"), (city, path)],
        extra_schema=[
            {
                "@type": "Service",
                "name": f"Roofing in {city}, TX",
                "serviceType": "Roofing contractor",
                "description": c["meta"],
                "provider": {"@id": BUSINESS_ID},
                "areaServed": {"@type": "City", "name": f"{city}, TX"},
                "url": canonical_for(path),
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}}
                    for q, a in c["faq"]
                ],
            },
        ],
    )


def areas_body(r):
    city_cards = "".join(
        f'<div class="benefit"><h3><a href="{r}{CITY_PAGES[c]}">{e(c)}, TX</a></h3><p>{CITY[c]["intro"]}</p></div>'
        for c in PRIORITY_AREAS
    )
    also = "".join(f"<li>{area_link(r, c)}, TX</li>" for c in ALSO_SERVING)
    return f"""{page_hero(r, "Roofing Service Areas in Dallas-Fort Worth", "Based in Denton County and serving homeowners across Denton, Collin, Dallas, Tarrant and Ellis counties.", img("Screenshot+2023-10-25+9.18.25+AM-1920w.png"), alt="Aerial view of a Dallas-Fort Worth neighborhood")}
<section class="section">
  <div class="container">
    <div class="section-title center"><h2>Where We Work Most</h2></div>
    <div class="benefits benefits--3">{city_cards}</div>
  </div>
</section>
<section class="section section--light" id="service-areas">
  <div class="container narrow center">
    <h2>Also Serving</h2>
    <ul class="areas">{also}</ul>
    <p>Counties: {", ".join(f"{c} County" for c in COUNTIES)}.</p>
    <p>We&rsquo;ve also done larger homes in Waxahachie, Ovilla and Red Oak. Not sure if we cover your neighborhood? Call or text <a href="tel:{PHONE}">{PHONE_DISPLAY}</a>.</p>
  </div>
</section>
{cta_band(r)}"""


page(
    "service-areas/",
    "Service Areas | Denton County & DFW | ACE Roofing & Construction",
    "Roofing in Denton, Southlake, Colleyville, Flower Mound, Highland Village, Argyle, Frisco, Prosper, Celina, McKinney, Allen, Lucas, Parker, Fairview & more.",
    areas_body,
    crumbs=[("Service Areas", "service-areas/")],
    page_type="CollectionPage",
)
for _city in CITY_PAGES:
    city_page(_city)


# --------------------------------------------------------------------------
# RESOURCES (articles)
# --------------------------------------------------------------------------
ARTICLES = [
    {
        "path": "resources/how-to-tell-if-roof-has-hail-damage/",
        "title": "How to Tell If Your Roof Has Hail Damage | ACE Roofing & Construction",
        "meta": "The signs of hail damage on a North Texas roof, what you can safely check from the ground, and when to call for a free roof inspection.",
        "h1": "How to Tell If Your Roof Has Hail Damage",
        "summary": "The signs of hail damage you can check from the ground, what a roofer looks for up close, and why timing matters for your insurance claim.",
        "date": "2026-11-18",
        "hero": IMG_STORM,
        "sections": [
            ("", [
                "Hail is the most common cause of roof damage in Dallas-Fort Worth, and most of it happens between March and June. The tricky part is that hail damage often can&rsquo;t be seen from the ground, and a damaged roof may not leak until months later. By then the storm can be hard to connect to the damage. Here is how to tell whether your roof may have been hit, and what to do next.",
            ]),
            ("Start with what you can see from the ground", [
                "You don&rsquo;t need to climb on your roof to find clues. In fact, you shouldn&rsquo;t: wet or damaged shingles are slippery, and a fall is far more costly than an inspection. Walk around your home and look for:",
                "<ul><li><strong>Dents in gutters, downspouts and metal vents.</strong> If soft metal is dented, the shingles took the same hits.</li><li><strong>Granules at the downspouts.</strong> Shingles are coated with small granules that protect them from the sun. Hail knocks them loose, and they wash out of the downspouts in small piles.</li><li><strong>Damage to outdoor items.</strong> Dents on your car, mailbox, grill, fence or the fins of your AC unit are a sign of hail big enough to hurt a roof.</li><li><strong>Torn window screens or chipped paint and siding</strong> on the side of the house that faced the storm.</li><li><strong>Shingle pieces in the yard</strong> after a storm with high winds.</li></ul>",
            ]),
            ("What hail damage looks like on shingles", [
                "On asphalt shingles, hail usually leaves round or irregular spots where the granules have been knocked off, exposing the dark mat underneath. These spots can feel soft, like a bruise on an apple, because the impact has cracked the mat. Larger hail can crack or split shingles outright and break the seal that holds them down, so they lift in the next strong wind.",
                "The damage isn&rsquo;t always obvious. A roof can look fine from the street and still have dozens of hits per slope. Shingles that have lost granules break down faster in the Texas sun, and cracked mats let water reach the underlayment. That is why hail damage often shows up as a leak a season or two later.",
            ]),
            ("Check inside, too", [
                "Look at your ceilings, especially in upstairs rooms and closets, for water stains or peeling paint. If you can safely get into your attic, look for damp insulation, water stains on the decking or daylight coming through. Any of these signs means it is time for a professional inspection.",
            ]),
            ("Why timing matters", [
                "Most homeowners insurance policies set a time limit for reporting storm damage, so check your policy. Reporting damage soon after the storm also makes it easier to show which storm caused it. If you wait until a leak appears, you may also be dealing with water damage inside your home that could have been prevented.",
                "After any storm with hail, a free inspection is the simplest way to find out where you stand. If there is damage, you will have photos and a written report before you call your insurance company. If there isn&rsquo;t, you have peace of mind.",
            ]),
            ("What happens during an ACE Roofing hail inspection", [
                "We inspect each slope of the roof, plus the ridge, vents, flashing, gutters and any skylights. We mark and photograph hail hits and other damage, check the attic where we can, and look at the siding, windows and fences for supporting evidence. You get a written report with photos that you can send to your insurance company, and we explain whether you need a repair, a full replacement or nothing at all.",
                "If you think your roof was hit by hail, <a href=\"../../contact/\">request a free roof inspection</a> or call <a href=\"tel:" + PHONE + "\">" + PHONE_DISPLAY + "</a>. We serve homeowners across Dallas-Fort Worth and can usually get to you quickly. You can also read <a href=\"../roof-insurance-claim-texas/\">how a roof insurance claim works in Texas</a>.",
            ]),
        ],
    },
    {
        "path": "resources/roof-insurance-claim-texas/",
        "title": "How a Roof Insurance Claim Works in Texas | ACE Roofing & Construction",
        "meta": "A step-by-step guide to filing a roof insurance claim in Texas after hail or wind damage: deadlines, the adjuster visit, your deductible and how to avoid scams.",
        "h1": "How a Roof Insurance Claim Works in Texas",
        "summary": "A step-by-step guide to filing a roof claim after hail or wind damage in Texas, including insurer deadlines, the adjuster visit and your deductible.",
        "date": "2026-11-18",
        "hero": IMG_INSURANCE,
        "sections": [
            ("", [
                "If hail or wind has damaged your roof, your homeowners insurance policy may pay for repairs or a full replacement. The process can feel confusing the first time. Here is how a roof claim usually works in Texas, step by step, along with the rules that protect you. This is general information, not legal advice. Your own policy and your insurance company have the final say on what is covered.",
            ]),
            ("1. Get your roof inspected", [
                "Before you call your insurance company, it helps to know whether you actually have damage. A roofing contractor can inspect the roof and document what they find with photos. That way you aren&rsquo;t opening a claim for a roof that turns out to be fine, and if there is damage, you have evidence ready. ACE Roofing provides <a href=\"../../contact/\">free roof inspections</a> and a written report you can share with your insurer.",
            ]),
            ("2. Report the claim to your insurance company", [
                "Call your insurance company or use its app or website to report the damage. Note the date of the storm, and keep a record of your claim number and everyone you speak to. Check your policy for the time limit on reporting storm damage, and don&rsquo;t wait until the last minute.",
                "Texas law sets deadlines for insurers once you file. Under the Prompt Payment of Claims Act (Texas Insurance Code Chapter 542), your insurance company generally has 15 days to acknowledge your claim and start its investigation. It then has 15 business days after receiving everything it asked for to accept or reject the claim, and once it accepts, it generally must pay within 5 business days. These deadlines can be extended in some cases, such as after a declared weather disaster.",
            ]),
            ("3. Protect your home from further damage", [
                "Most policies expect you to take reasonable steps to prevent more damage, like tarping an active leak. Keep receipts for any emergency repairs. If your roof is leaking, call us any time. We offer 24/7 emergency service.",
            ]),
            ("4. Meet the adjuster", [
                "Your insurance company will send an adjuster to inspect the damage. It is a good idea to have your roofer there too, so they can show the adjuster the damage they documented. The adjuster then writes up an estimate of what the policy covers.",
                "In Texas, a roofing contractor who is doing the work on your home can&rsquo;t act as your public adjuster or negotiate the claim for you. A good roofer can document the damage, meet the adjuster on the roof and answer questions about repair methods, but the claim itself is between you and your insurer. If you need someone to represent you, Texas licenses public adjusters for that.",
            ]),
            ("5. Review the estimate and pay your deductible", [
                "Once you have the insurer&rsquo;s estimate, your roofer can review it with you and explain any items that may be missing. If you disagree with the estimate, contact your insurance company and ask how to request a review.",
                "Texas law requires you to pay your deductible, and it is illegal for a contractor to offer to waive, rebate or absorb it. A roofer who offers to cover your deductible is breaking the law, and that offer is a red flag for other shortcuts. You can read more on the <a href=\"https://www.tdi.texas.gov/Consumer/storms/roofing-and-insurance-know-the-law.html\" rel=\"noopener\" target=\"_blank\">Texas Department of Insurance website</a>.",
            ]),
            ("6. Schedule the work and close out the claim", [
                "Many policies pay in two parts: an amount up front, and the rest (often called recoverable depreciation) after the work is complete and you send the final invoice. Your roofer should give you a final invoice and any photos your insurer asks for.",
            ]),
            ("How to avoid storm-chaser scams", [
                "After big hail storms, out-of-town crews often go door to door. Before you sign anything, get a written estimate on company letterhead with a local phone number, check online reviews, never pay the full amount up front, and be wary of anyone who pressures you to sign right away or offers to cover your deductible.",
                "If you have storm damage in Dallas-Fort Worth, <a href=\"../../contact/\">schedule a free roof inspection</a> with ACE Roofing or call <a href=\"tel:" + PHONE + "\">" + PHONE_DISPLAY + "</a>. Not sure whether you have damage? Read <a href=\"../how-to-tell-if-roof-has-hail-damage/\">how to tell if your roof has hail damage</a>.",
            ]),
        ],
    },
]


def article_page(a):
    def body(r):
        parts = []
        for h, ps in a["sections"]:
            if h:
                parts.append(f"<h2>{e(h)}</h2>")
            for p in ps:
                parts.append(p if p.startswith("<ul") else f"<p>{p}</p>")
        others = "".join(
            f'<li><a href="{r}{o["path"]}">{e(o["h1"])}</a></li>' for o in ARTICLES if o is not a
        )
        return f"""{page_hero(r, a["h1"], a["summary"], a["hero"], button=False, alt="")}
<section class="section">
  <div class="container narrow prose article">
    <p class="post-meta">By ACE Roofing &amp; Construction &middot; Updated {a["date"]}</p>
    {"".join(parts)}
    <h2>More Roofing Resources</h2>
    <ul>{others}<li><a href="{r}resources/">All roofing resources</a></li></ul>
  </div>
</section>
{cta_band(r)}"""

    page(
        a["path"], a["title"], a["meta"], body,
        crumbs=[("Resources", "resources/"), (a["h1"], a["path"])],
        extra_schema=[{
            "@type": "Article",
            "headline": a["h1"],
            "description": a["meta"],
            "datePublished": a["date"],
            "dateModified": a["date"],
            "image": a["hero"],
            "author": {"@id": BUSINESS_ID},
            "publisher": {"@id": BUSINESS_ID},
            "mainEntityOfPage": canonical_for(a["path"]),
        }],
    )


def resources_body(r):
    items = "".join(
        f'<div class="benefit"><h3><a href="{r}{a["path"]}">{e(a["h1"])}</a></h3><p>{e(a["summary"])}</p></div>'
        for a in ARTICLES
    )
    return f"""{page_hero(r, "Roofing Resources", "Practical guides for Dallas-Fort Worth homeowners on hail damage, insurance claims and taking care of your roof.", IMG_REPAIR, button=False, alt="")}
<section class="section">
  <div class="container">
    <div class="benefits">{items}</div>
  </div>
</section>
{cta_band(r)}"""


page(
    "resources/",
    "Roofing Resources for DFW Homeowners | ACE Roofing & Construction",
    "Guides for Dallas-Fort Worth homeowners: how to spot hail damage, how roof insurance claims work in Texas, and how to take care of your roof.",
    resources_body,
    crumbs=[("Resources", "resources/")],
    page_type="CollectionPage",
)
for _a in ARTICLES:
    article_page(_a)


# --------------------------------------------------------------------------
# REDIRECTS from old site URLs (GitHub Pages can't send 301s, so these are
# small noindex pages with a canonical tag and an instant meta refresh).
# --------------------------------------------------------------------------
REDIRECTS = {
    "services/roof-repair/": "our-services/residential-roofing/roof-repair/",
    "services/roof-replacement/": "our-services/residential-roofing/roof-replacement/",
    "services/storm-damage-repair/": "our-services/residential-roofing/storm-damage-repair/",
    "services/gutter-services/": "our-services/gutters/",
    "services/": "our-services/",
    "our-services/commercial-roofing/": "our-services/",
}
for _old, _new in REDIRECTS.items():
    _target = canonical_for(_new)
    _dir = os.path.join(OUT, _old)
    os.makedirs(_dir, exist_ok=True)
    with open(os.path.join(_dir, "index.html"), "w") as f:
        f.write(f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<title>Moved | ACE Roofing &amp; Construction</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{_target}">
<meta http-equiv="refresh" content="0; url={_target}">
</head>
<body>
<p>This page has moved to <a href="{_target}">{_target}</a>.</p>
</body>
</html>
""")


# --------------------------------------------------------------------------
# 404 (written to root as 404.html)
# --------------------------------------------------------------------------
def nf_body(r):
    return f"""<section class="not-found">
  <div class="container">
    <img class="spade-divider" src="{SPADE_GOLD}" alt="" width="70" height="72">
    <h1>Page Not Found</h1>
    <p>Sorry, we couldn&rsquo;t find that page. Let&rsquo;s get you back on track.</p>
    <p><a class="btn" href="/">Back To Home</a> <a class="btn btn--dark" href="tel:{PHONE}">{PHONE_DISPLAY}</a></p>
  </div>
</section>"""


PAGES_FOR_SITEMAP = list(PAGES)
# 404 must use root-absolute asset paths because it is served at any URL.
page("__404/", "Page Not Found | ACE Roofing & Construction", "The page you are looking for could not be found.", nf_body)
src = os.path.join(OUT, "__404", "index.html")
with open(src) as f:
    doc = f.read().replace('href="../', 'href="/').replace('src="../', 'src="/')
doc = doc.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">', 1)
doc = _re.sub(r'<link rel="canonical"[^>]*>\n', '', doc)
with open(os.path.join(OUT, "404.html"), "w") as f:
    f.write(doc)
os.remove(src)
os.rmdir(os.path.join(OUT, "__404"))

PRIORITY = {"": "1.0", "our-services/": "0.9", "contact/": "0.9"}
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in PAGES_FOR_SITEMAP:
        pr = PRIORITY.get(p, "0.8")
        f.write(f"  <url><loc>{canonical_for(p)}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

print("built", len(PAGES_FOR_SITEMAP), "pages + 404")
