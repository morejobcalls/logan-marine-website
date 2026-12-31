#!/usr/bin/env python3
"""Logan Marine static site generator.

    python3 _src/build.py

Writes every page's index.html (plus 404.html, sitemap.xml, robots.txt) into the repo root.
Never touches /instant-quote/ or /assets/price-tool/ (owned by the price-tool build).
All internal links are written relative, so the same files work on the GitHub Pages
preview subpath and on https://loganmarine.com/.
"""
import html, json, os, re

# ===================== SITE CONSTANTS (change here, then rebuild) =====================
PREVIEW = True            # True = noindex on every page + robots.txt Disallow. Set False at go-live.
SITE = "https://loganmarine.com"
PHONE = "910-319-7690"    # main office line from the current site. Tracked line: see TRACKED_PHONE in assets/site.js
EMAIL = "info@loganmarine.com"
STREET = "406 Biscayne Dr"
CITY, REGION, ZIP = "Wilmington", "NC", "28411"
BOOKING_URL = "https://docks.loganmarines.com/consultation-b"   # Waterfront Consultation calendar (GHL)
PRICE_PATH = "instant-quote/"                                    # price tool, built separately
INSTAGRAM = "https://www.instagram.com/loganmarinenc/"
FACEBOOK = "https://www.facebook.com/profile.php?id=100063821761882"
LICENSE = "74511"
GOOGLE_RATING = "4.9"
CAREERS_FORM = "https://forms.gle/SSGc8jnCFjSTkCRu7"
GTM_ID = "GTM-5CPKHP8"    # the container on the current site (all 26 pages). Only emitted when PREVIEW is False.
# =====================================================================================

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMGS = json.load(open(os.path.join(os.path.dirname(__file__), "images.json")))
PHONE_DIGITS = re.sub(r"\D", "", PHONE)
PROTECTED = ("instant-quote", os.path.join("assets", "price-tool"))
RETIRED = [("career-opportunities/", "about-us/")]   # David 12/23: no careers page
esc = html.escape

# ---------------------------------------------------------------- images
def _src(f, w):
    m = IMGS[f]
    return f"@/assets/img/{m['slug']}-{w}.webp"

def img(f, alt, sizes="100vw", cls="", eager=False, prefer=960, attrs=""):
    m = IMGS[f]
    widths = m["widths"]
    srcset = ", ".join(f"{_src(f, w)} {min(w, m['w'])}w" for w in widths)
    base = max([w for w in widths if w <= prefer] or [widths[0]])
    bw = min(base, m["w"]); bh = round(m["h"] * bw / m["w"])
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{_src(f, base)}" srcset="{srcset}" sizes="{sizes}" '
            f'width="{bw}" height="{bh}" alt="{esc(alt)}" {load}{(" " + attrs) if attrs else ""}>')

def largest(f):
    return _src(f, IMGS[f]["widths"][-1])

def abs_img(f, w=960):
    return SITE + _src(f, max([x for x in IMGS[f]["widths"] if x <= w] or IMGS[f]["widths"][:1]))[1:]

# ---------------------------------------------------------------- icons
ICON = {
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "sms": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
 "tag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
 "x": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
 "caret": '<svg class="caret" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
}

def tel(label=None, cls="", icon=False):
    t = f'<span data-phone-text>{PHONE}</span>' if label is None else esc(label).replace(PHONE, f'<span data-phone-text>{PHONE}</span>')
    i = ICON["phone"] if icon else ""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="tel:+1{PHONE_DIGITS}" data-phone="tel">{i}{t}</a>'

def sms(label="Text us", cls="", icon=False):
    i = ICON["sms"] if icon else ""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="sms:+1{PHONE_DIGITS}" data-phone="sms">{i}{esc(label).replace(PHONE, f"<span data-phone-text>{PHONE}</span>")}</a>'

def btn_price(label="Get My Price", cls="btn btn-price"):
    return f'<a class="{cls}" href="@/{PRICE_PATH}">{ICON["tag"]}{esc(label)}</a>'

def btn_book(label="Book a Waterfront Consultation", cls="btn btn-navy"):
    return f'<a class="{cls}" href="{BOOKING_URL}" target="_blank" rel="noopener">{ICON["cal"]}{esc(label)}</a>'

# ---------------------------------------------------------------- navigation data
SERVICES = [
 ("marine-construction-company-wilmington-nc/piers-gazebos/", "Piers & Gazebos", "Fishing piers, platforms and covered gazebos.", "02_Bald-Eagle-scaled.webp"),
 ("marine-construction-company-wilmington-nc/floating-docks/", "Floating Docks", "Docks that rise and fall with the tide.", "Marys-Favorites-23-web-or-mls-Salters-Haven-Marina-12.webp"),
 ("marine-construction-company-wilmington-nc/custom-lift-solutions/", "Boat & Jet Ski Lifts", "Cradle, elevator and PWC lift systems.", "bd11-1.jpg"),
 ("marine-construction-company-wilmington-nc/driven-pilings/", "Driven Pilings", "Hammer-driven foundations, wrapped against worms.", "2517729063800904454_14087712284.webp"),
 ("bulkheads/", "Bulkheads & Seawalls", "Vinyl, concrete and timber shoreline walls.", "2213605479593383889_14087712284.webp"),
 ("docking-facilities/", "Docking Facilities", "Private and community docks, start to finish.", "docking3.webp"),
 ("dock-deck-repairs-southeastern-nc/", "Dock & Deck Repair", "Pilings, boards, floats and storm damage.", "2287429655235903746_14087712284.webp"),
 ("marinas/", "Marinas", "Marina construction and expansion.", "Marys-Favorites-20-web-or-mls-Salters-Haven-Marina-9.webp"),
 ("boardwalks/", "Boardwalks", "Waterfront walkways and river walks.", "Shallotte-riverwalk-1-scaled.webp"),
 ("bridges/", "Bridges", "Timber, pedestrian and vehicular bridges.", "02-Use-this-in-Featured-Projects-Section-Malmo_2-s.jpg"),
]
AREAS = [
 ("marine-construction-company-wilmington-nc/", "Wilmington"),
 ("wrightsville-beach/", "Wrightsville Beach"),
 ("carolina-beach/", "Carolina Beach"),
 ("leland-nc/", "Leland"),
 ("southport/", "Southport"),
 ("topsail-beach/", "Topsail Beach"),
 ("hampstead-nc/", "Hampstead"),
 ("oak-island-nc/", "Oak Island"),
 ("sneads-ferry-nc/", "Sneads Ferry"),
]
WORK = [
 ("docking-facilities/", "Docks & Gazebos Gallery"),
 ("bulkheads/", "Bulkheads Gallery"),
 ("marinas/", "Marinas Gallery"),
 ("boardwalks/", "Boardwalks Gallery"),
 ("bridges/", "Bridges Gallery"),
 ("videos/", "Project Videos"),
 ("testimonials/", "Testimonials"),
]
ABOUT = [
 ("about-us/", "About Logan Marine"),
 ("how-to-find/", "How to Hire a Marine Contractor"),
 ("faq/", "FAQ"),
 ("schedule-consultation/", "Waterfront Consultation"),
]

# ---------------------------------------------------------------- chrome
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Montserrat:wght@400;500;600;700&display=swap">')

def brand_lockup():
    """The script "Logan / MARINE" signature on its own (David 12/23: the two logos are kept apart;
    the round flag logo lives in the home hero and the footer). Always the PNG, never a font."""
    return '<img class="wm" src="@/assets/brand/wordmark-navy.png" width="763" height="416" alt="Logan Marine">'

def dd(items):
    return '<ul class="dd">' + "".join(f'<li><a href="@/{p}">{esc(n)}</a></li>' for p, n, *_ in items) + "</ul>"

def header():
    nav = (f'<nav class="nav" aria-label="Main"><ul>'
           f'<li><button type="button" aria-haspopup="true">Services{ICON["caret"]}</button>{dd([("services/", "All Services")] + SERVICES)}</li>'
           f'<li><button type="button" aria-haspopup="true">Areas{ICON["caret"]}</button>{dd(AREAS)}</li>'
           f'<li><button type="button" aria-haspopup="true">Our Work{ICON["caret"]}</button>{dd(WORK)}</li>'
           f'<li><button type="button" aria-haspopup="true">About{ICON["caret"]}</button>{dd(ABOUT)}</li>'
           f'<li><a href="@/bridges/">Bridges</a></li>'
           f'</ul></nav>')
    top = (f'<div class="topbar"><div class="wrap"><div class="tb-items"><span>Serving the Cape Fear coast since 2013</span>'
           f'<span>NC License #{LICENSE}</span><span>{GOOGLE_RATING}&#9733; on Google</span></div>'
           f'<div class="tb-items"><span><a href="{BOOKING_URL}" target="_blank" rel="noopener">Book a Waterfront Consultation</a></span>'
           f'<span>{tel()}</span></div></div></div>')
    hdr = (f'<header class="site-header"><div class="wrap">'
           f'<a class="brand" href="@/" aria-label="Logan Marine home">{brand_lockup()}</a>'
           f'{nav}<div class="hdr-cta">{tel(cls="hdr-phone")}{btn_price()}'
           f'<button class="menu-btn" type="button" data-menu-open aria-label="Open menu">{ICON["menu"]}</button></div></div></header>')
    def grp(title, items):
        return f'<details><summary>{title}</summary><ul>' + "".join(f'<li><a href="@/{p}">{esc(n)}</a></li>' for p, n, *_ in items) + "</ul></details>"
    mnav = (f'<div class="mnav" id="mnav" aria-label="Menu"><div class="mnav-top">'
            f'<a class="brand" href="@/" aria-label="Logan Marine home">{brand_lockup()}</a>'
            f'<button class="menu-btn" type="button" data-menu-close aria-label="Close menu">{ICON["x"]}</button></div>'
            f'<a class="mnav-link" href="@/">Home</a><a class="mnav-link" href="@/bridges/">Bridges</a>'
            f'{grp("Services", [("services/", "All Services")] + SERVICES)}{grp("Areas We Serve", AREAS)}{grp("Our Work", WORK)}{grp("About", ABOUT)}'
            f'{btn_price()}{btn_book()}{tel(cls="btn btn-line", icon=True, label="Call " + PHONE)}</div>')
    return top + hdr + mnav

def actionbar():
    return (f'<div class="actionbar" aria-label="Quick actions">{tel("Call", icon=True)}'
            f'{sms("Text", icon=True)}<a class="ab-price" href="@/{PRICE_PATH}">{ICON["tag"]}Get My Price</a></div>')

def footer():
    svc = "".join(f'<li><a href="@/{p}">{esc(n)}</a></li>' for p, n, *_ in SERVICES)
    ar = "".join(f'<li><a href="@/{p}">{esc(n)}</a></li>' for p, n in AREAS)
    co = "".join(f'<li><a href="@/{p}">{esc(n)}</a></li>' for p, n in ABOUT[:3] + [("testimonials/", "Testimonials"), ("videos/", "Videos"), ("privacy-policy/", "Privacy Policy")])
    return (f'<footer class="site-footer"><div class="sig"><div class="wrap">'
            f'<img class="wm" src="@/assets/brand/wordmark-white.png" width="763" height="416" alt="Logan Marine" loading="lazy">'
            f'<div class="sig-cz">Design <i>|</i> Build</div><div class="sig-tag">Vitalizing your waterfront real estate</div></div></div>'
            f'<div class="wrap"><div class="fgrid">'
            f'<div><div class="fbrand"><img src="@/assets/brand/logo-192.webp" width="62" height="62" alt="" loading="lazy"><b>Dock Solid</b></div>'
            f'<address class="nap">Logan Marine LLC<br>{esc(STREET)}<br>{CITY}, {REGION} {ZIP}<br>{tel()}<br><a href="mailto:{EMAIL}">{EMAIL}</a></address>'
            f'<p style="margin-top:14px">NC License #{LICENSE}<br>Serving New Hanover, Brunswick, Pender and Onslow Counties</p>'
            f'<p><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a> &middot; <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @loganmarinenc</a></p></div>'
            f'<div><h4>Services</h4><ul>{svc}</ul></div><div><h4>Areas</h4><ul>{ar}</ul></div><div><h4>Company</h4><ul>{co}</ul>'
            f'<div style="margin-top:18px">{btn_price(cls="btn btn-price")}</div></div></div>'
            f'<div class="fbottom"><span>&copy; <span id="yr">2026</span> Logan Marine LLC. All rights reserved.</span>'
            f'<span>Ballpark prices from the price tool are sent by email, never shown on this site.</span></div></div></footer>')

# ---------------------------------------------------------------- components
def hero(h1, lead, image, eyebrow="", alt="", size="", ctas="price", crumbs=None, note=True, tag=False):
    eb = f'<span class="eyebrow">{eyebrow}</span>' if eyebrow else ""
    if tag:
        eb = '<span class="hero-tag">Design <i>|</i> Build</span>' + eb
    cr = ""
    if crumbs:
        cr = '<nav class="crumbs" aria-label="Breadcrumb"><a href="@/">Home</a>' + "".join(
            f'<span>/</span>' + (f'<a href="@/{p}">{esc(n)}</a>' if p else esc(n)) for p, n in crumbs) + "</nav>"
    if ctas == "price":
        b = btn_price() + btn_book(cls="btn btn-ghost")
    elif ctas == "book":
        b = btn_book(cls="btn btn-price") + btn_price("Get My Price", cls="btn btn-ghost")
    else:
        b = ""
    nt = (f'<p class="hero-note">Or call or text {tel()}. Your ballpark price comes by email.</p>' if (note and ctas == "price")
          else (f'<p class="hero-note">Or call or text {tel()}.</p>' if note and ctas else ""))
    im = img(image, alt or h1, cls="hero-img", eager=True, prefer=1600) if image else ""
    flag = '<img class="hero-flag" src="@/assets/brand/logo-400.webp" width="400" height="400" alt="Logan Marine flag logo">' if tag else ""
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return (f'<section class="hero {size}">{im}<div class="wrap">{cr}{eb}<h1>{h1}</h1>{lead_html}'
            f'{"<div class=btn-row>" + b + "</div>" if b else ""}{nt}{flag}</div></section>')

def trust():
    return ('<section class="trust" aria-label="Why Logan Marine"><ul>'
            '<li><b>Since 2013</b>on the Cape Fear coast</li>'
            '<li><b>200+</b>waterfront jobs</li>'
            f'<li><b>{GOOGLE_RATING}&#9733;</b>Google rating</li>'
            f'<li><b>#{LICENSE}</b>NC contractor license</li>'
            '<li class="full"><b>2022 SBA</b>Subcontractor of the Year</li></ul></section>')

STRIP = [("docking-facilities/", "Docking"), ("bulkheads/", "Bulkheads"), ("marinas/", "Marinas"), ("bridges/", "Bridges")]
CLIENTS = "LDI, Salters Haven, Sloop Point Marina, Helms Port, ECC, USMC, DRH, CWC"

def strip():
    """Royal-blue gradient band with the pipe-separated service list (style board direction A)."""
    return ('<nav class="strip" aria-label="What we build"><ul>'
            + "".join(f'<li><a href="@/{p}">{esc(n)}</a></li>' for p, n in STRIP) + "</ul></nav>")

def clients():
    """Client-logo strip from the portfolio (one image; split into two rows on phones by CSS)."""
    return (f'<section class="clients" aria-label="Clients"><div class="wrap">'
            f'<img src="@/assets/brand/clients.webp" width="2200" height="264" alt="{CLIENTS}" loading="lazy">'
            f'<span class="cl-row cl-1" aria-hidden="true"></span><span class="cl-row cl-2" aria-hidden="true"></span></div></section>')

def sec(inner, cls="", wrap_cls="wrap", id_=""):
    i = f' id="{id_}"' if id_ else ""
    return f'<section class="sec {cls}"{i}><div class="{wrap_cls}">{inner}</div></section>'

def head2(title, eyebrow="", lead="", center=False):
    eb = f'<span class="eyebrow">{eyebrow}</span>' if eyebrow else ""
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<div class="sec-head{" center" if center else ""}">{eb}<h2>{title}</h2>{ld}</div>'

def service_cards(items=None, cls=""):
    items = items or SERVICES
    out = []
    for p, n, d, im in items:
        out.append(f'<a class="card" href="@/{p}">{img(im, n + " by Logan Marine", sizes="(min-width:900px) 25vw, 50vw", prefer=480)}'
                   f'<div class="cb"><h3>{esc(n)}</h3><p>{esc(d)}</p></div></a>')
    return f'<div class="cards {cls}">' + "".join(out) + "</div>"

def price_callout(title="Want a ballpark before you call?", text="Pick a dock layout, tell us roughly how long your pier needs to be and which options you want. Your ballpark price comes by email."):
    return f'<div class="price-call"><div><h3>{title}</h3><p>{text}</p></div><div>{btn_price()}</div></div>'

def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def chips(items):
    return '<ul class="chips">' + "".join(f'<li><a href="@/{p}">{esc(n)}</a></li>' for p, n in items) + "</ul>"

def area_chips(exclude=""):
    return chips([(p, n) for p, n in AREAS if p != exclude])

TESTIMONIALS = {
 "hadel": ("Bill Hadel", "Wilmington, North Carolina", ["Dave and his team did a great job constructing our 300 foot dock. Excellent materials and workmanship is evident in every aspect of the build. Can not recommend them enough."]),
 "mcferrin": ("Dan McFerrin", "Senior Program Manager, ECC", [
    "David Logan demonstrated exceptional capability, regional niche expertise, and excellent flexibility and teamwork to overcome project challenges and complications. For example, when project specifications required clarifications to pier elevations, David Logan provided technical advice and guidance that helped the government determine the elevation. Such outstanding efforts were commended by the Marine Corps Community Services (MCCS).",
    "Additionally, one of the construction sites was located inside an archaeological zone in a marina at Camp Lejeune, requiring additional coordination to obtain environmental and archaeological work permits during the design phase. Logan Marine provided significant effort over the design phase to coordinate the permits and drawings on time and across multiple stakeholders. While there were restrictions on the archaeological zone, David stepped in and offered a directional drilling methodology to get the job done smoothly and safely. We truly found that David and his team have a \u201cWhatever it takes\u201d attitude.",
    "Additionally, their core values were in alignment with ECC\u2019s core values \u201cFriendship, People, Safety, Service, and Prosperity\u201d. ECC strongly believes that Logan Marine will be one of the best-growing organizations in the near future."]),
 "paluso": ("Pat Paluso", "General Manager, Civil Works Contracting", ["Definitely will continue working with Logan Marine. Mr. Logan is a knowledgable and motivated individual who is willing to take the extra steps necessary to complete a project. He deals with typical project problems and deficiencies in an effective and timely manner."]),
 "brian": ("Brian & Janice", "Wilmington, North Carolina", [
    "We were thrilled to see our pier completely intact looking like new after the power washing by Hurricane Florence. The floating deck platforms gave just enough so the pilings were not driven up or dislodged during the lengthy pounding during the high tides. We had expected to return to find a pier with no deck and pilings going in different directions, facing an expensive rebuild as had been the experience of our two previous piers. All 470 feet of your pier held together just fine with no damage. All of the shingles on the 24\u2032 x 24\u2032 gazebo at the end are still in place, too. We sat out there after the storm thanking our lucky stars.",
    "We are very impressed with the work done by you and your crew and you should all be proud you make a pier to last through the worst. Living across from the North End of Carolina Beach at the Inlet we received the full wave and wind action with no protection.",
    "Again, Thank you for building a sturdy pier that doesn\u2019t need to be rebuilt."]),
}

def quote(key, short=False):
    n, w, ps = TESTIMONIALS[key]
    ps = ps[:1] if short else ps
    body = "".join(f"<p>{esc(p)}</p>" for p in ps)
    return f'<blockquote class="quote">{body}<footer>{esc(n)}<span>{esc(w)}</span></footer></blockquote>'

def quotes(keys, short=False):
    return '<div class="quotes">' + "".join(quote(k, short) for k in keys) + "</div>"

def faq_block(items, groups=None):
    """items: list of (q, answer_html). Returns html; schema is built from the same list."""
    out = ['<div class="faq">']
    for q, a in items:
        if q.startswith("##"):
            out.append(f'<h3 class="grp">{esc(q[2:].strip())}</h3>'); continue
        out.append(f'<details><summary>{esc(q)}</summary><div class="a">{a}</div></details>')
    out.append("</div>")
    return "".join(out)

def faq_schema(items):
    ents = []
    for q, a in items:
        if q.startswith("##"): continue
        txt = re.sub(r"<[^>]+>", " ", a); txt = re.sub(r"\s+", " ", html.unescape(txt)).strip()
        ents.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": txt}})
    return {"@type": "FAQPage", "mainEntity": ents}

def gallery(files, alt, gid="g1", show=24):
    out = [f'<div class="gallery" id="{gid}">']
    for i, f in enumerate(files):
        hid = " hidden" if i >= show else ""
        out.append(f'<a href="{largest(f)}"{hid}>{img(f, f"{alt}, photo {i + 1}", sizes="(min-width:1000px) 25vw, (min-width:700px) 33vw, 50vw", prefer=480)}</a>')
    out.append("</div>")
    if len(files) > show:
        out.append(f'<div class="more-wrap"><button class="btn btn-line" type="button" data-more="{gid}">Show all {len(files)} photos</button></div>')
    return "".join(out)

FORM_N = [0]
def lead_form(form_name="Waterfront Consultation Request", title="Request a Waterfront Consultation", sub="Tell us a little about your property. David or the office will call you to set a time."):
    FORM_N[0] += 1; fid = f"f{FORM_N[0]}"
    return f'''<div class="form-card form-box"><h3>{title}</h3><p class="sub">{sub}</p>
<form class="lead-form" data-form-name="{esc(form_name)}" novalidate>
<div class="row2"><div class="f"><label for="n-{fid}">Name</label><input id="n-{fid}" name="name" autocomplete="name" required></div>
<div class="f"><label for="p-{fid}">Phone</label><input id="p-{fid}" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div></div>
<div class="f"><label for="e-{fid}">Email</label><input id="e-{fid}" name="email" type="email" autocomplete="email"></div>
<div class="f"><label for="a-{fid}">Waterfront property address</label><input id="a-{fid}" name="address" autocomplete="street-address" placeholder="Street, town"></div>
<div class="f"><label for="m-{fid}">What are you thinking about building or fixing?</label><textarea id="m-{fid}" name="message" placeholder="New dock and gazebo, boat lift, bulkhead, repair..."></textarea></div>
<div class="hp" aria-hidden="true"><label>Company<input name="company" tabindex="-1" autocomplete="off"></label></div>
<button class="btn btn-price" type="submit">Request My Consultation</button>
<p class="err" role="alert"></p>
<p class="fine">By sending this you agree Logan Marine may call, text or email you about your project. Reply STOP to opt out of texts.</p>
</form><div class="thanks" role="status"><h3>Got it. Thank you.</h3><p>We will reach out shortly to set up your Waterfront Consultation. Want to pick a time now?</p>{btn_book("Pick a time on the calendar")}<p style="margin-top:14px">Or call {tel()}</p></div></div>'''

def cta_band(title="Book a Waterfront Consultation", text=None):
    text = text or ("Sit down with David, usually at our Wilmington office, or at your property if that works better. "
                    "See docks we have built nearby, lay out your dock on your own lot, and leave with a real number.")
    return (f'<section class="cta-band" id="consultation"><div class="wrap"><div><span class="eyebrow">The next step</span><h2>{title}</h2><p>{text}</p>'
            + checks(["Tour finished Logan Marine docks near the office",
                      "Your lot on the big screen: county GIS and aerials",
                      "A scaled layout drawn to CAMA rules",
                      "A real number for your project, not a guess"])
            + f'<div class="btn-row">{btn_book(cls="btn btn-price")}{tel("Call " + PHONE, cls="btn btn-ghost", icon=True)}</div>'
            + f'<p class="alt">Rather text? {sms("Text " + PHONE)}. Just want a ballpark first? <a href="@/{PRICE_PATH}">Get My Price</a>.</p></div>'
            + lead_form() + "</div></section>")

# ---------------------------------------------------------------- schema
def org_schema():
    return {
        "@type": ["HomeAndConstructionBusiness", "GeneralContractor"], "@id": SITE + "/#business",
        "name": "Logan Marine", "legalName": "Logan Marine LLC", "url": SITE + "/",
        "logo": SITE + "/assets/brand/logo-512.png", "image": abs_img("DSC_0953-scaled.webp", 1600),
        "telephone": "+1-" + PHONE, "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": CITY, "addressRegion": REGION, "postalCode": ZIP, "addressCountry": "US"},
        "founder": {"@type": "Person", "name": "David Logan"}, "foundingDate": "2013",
        "description": "Marine construction contractor in Wilmington, NC: docks, piers, gazebos, boat lifts, floating docks, driven pilings, bulkheads, marinas, boardwalks and bridges on the southeastern North Carolina coast.",
        "areaServed": [{"@type": "City", "name": n + ", NC"} for _, n in AREAS] + [{"@type": "AdministrativeArea", "name": c + " County, NC"} for c in ("New Hanover", "Brunswick", "Pender", "Onslow")],
        "sameAs": [FACEBOOK, INSTAGRAM],
    }

def service_schema(name, path, desc, area=None):
    return {"@type": "Service", "name": name, "serviceType": name, "url": SITE + "/" + path, "description": desc,
            "provider": {"@id": SITE + "/#business"},
            "areaServed": [{"@type": "City", "name": area + ", NC"}] if area else [{"@type": "AdministrativeArea", "name": c + " County, NC"} for c in ("New Hanover", "Brunswick", "Pender", "Onslow")]}

def crumbs_schema(path, title, crumbs):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    for i, (p, n) in enumerate(crumbs or [], start=2):
        items.append({"@type": "ListItem", "position": i, "name": n, "item": SITE + "/" + (p or path)})
    return {"@type": "BreadcrumbList", "itemListElement": items}

# ---------------------------------------------------------------- page assembly
PAGES = []

def page(path, title, desc, body, schema=None, og_image="DSC_0953-scaled.webp", crumbs=None, h1=None, new=False):
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, schema=schema or [], og=og_image, crumbs=crumbs, h1=h1, new=new))

def rel_prefix(path):
    depth = path.count("/")
    return "../" * depth if depth else "./"

def render(p):
    prefix = rel_prefix(p["path"])
    canonical = SITE + "/" + p["path"]
    graph = [org_schema(), {"@type": "WebPage", "@id": canonical + "#webpage", "url": canonical, "name": p["title"], "description": p["desc"], "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#business"}}]
    if p["path"] == "":
        graph.append({"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Logan Marine", "publisher": {"@id": SITE + "/#business"}})
    if p["crumbs"]:
        graph.append(crumbs_schema(p["path"], p["title"], p["crumbs"]))
    graph += p["schema"]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    robots = '<meta name="robots" content="noindex, nofollow">' if PREVIEW else '<meta name="robots" content="index, follow, max-image-preview:large">'
    body = p["body"]
    gtm_head = gtm_body = ""
    if GTM_ID and not PREVIEW:
        gtm_head = ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
                    "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
                    f"j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>\n")
        gtm_body = f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>'
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["desc"])}">
{robots}
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Logan Marine">
<meta property="og:title" content="{esc(p["title"])}">
<meta property="og:description" content="{esc(p["desc"])}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{abs_img(p["og"], 1600)}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#011341">
<link rel="icon" type="image/png" sizes="32x32" href="@/assets/brand/favicon-32.png">
<link rel="apple-touch-icon" href="@/assets/brand/apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="@/assets/site.css">
<script type="application/ld+json">{ld}</script>
{gtm_head}</head>
<body>
{gtm_body}
<a class="skip" href="#main">Skip to content</a>
{header()}
<main id="main">
{body}
</main>
{footer()}
{actionbar()}
<script src="@/assets/site.js" defer></script>
<script src="@/assets/consult.js" defer></script>
</body>
</html>
'''
    doc = doc.replace("@/", prefix)
    return doc

def write(path, content):
    full = os.path.join(ROOT, path)
    for prot in PROTECTED:
        if os.path.abspath(full).startswith(os.path.join(ROOT, prot)):
            raise SystemExit(f"refusing to write protected path {path}")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(content)

def build():
    import pages  # noqa: registers PAGES
    pages.register()
    seen = set()
    for p in PAGES:
        assert p["path"] not in seen, p["path"]; seen.add(p["path"])
        write(os.path.join(p["path"], "index.html"), render(p))
    # 404: links resolve from the site root (works on the github.io subpath too)
    nf = dict(path="404/", title="Page Not Found | Logan Marine", desc="That page moved or never existed.", schema=[], og="DSC_0953-scaled.webp", crumbs=None, h1=None,
              body=pages.not_found_body())
    d = render(nf).replace('href="../', 'href="').replace('src="../', 'src="').replace("srcset=\"../", "srcset=\"")
    d = re.sub(r'(srcset="[^"]*")', lambda m: m.group(1).replace(" ../", " "), d)
    d = d.replace("<head>", "<head>\n<script>(function(){var b=location.hostname.endsWith('github.io')?'/'+location.pathname.split('/')[1]+'/':'/';document.write('<base href=\"'+b+'\">');})();</script>", 1)
    d = d.replace(f'<link rel="canonical" href="{SITE}/404/">', "")
    write("404.html", d)
    # sitemap (+ page-sitemap.xml / sitemap_index.xml, the Yoast addresses Google already knows)
    # retired pages: a stub that forwards (the real 301 is set at the host on go-live, see redirects.md)
    for old, new in RETIRED:
        write(os.path.join(old, "index.html"), f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
              f'<meta http-equiv="refresh" content="0; url=../{new}"><link rel="canonical" href="{SITE}/{new}"><title>Page moved | Logan Marine</title></head>'
              f'<body><h1>This page has moved</h1><p><a href="../{new}">Continue to Logan Marine</a></p></body></html>\n')
    urls = "".join(f"<url><loc>{SITE}/{p['path']}</loc></url>" for p in PAGES)
    sm = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n'
    write("sitemap.xml", sm); write("page-sitemap.xml", sm)
    write("sitemap_index.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><sitemap><loc>{SITE}/sitemap.xml</loc></sitemap></sitemapindex>\n')
    robots = ("# PREVIEW: keep crawlers out until go-live. Set PREVIEW = False in _src/build.py and rebuild.\nUser-agent: *\nDisallow: /\n" if PREVIEW
              else f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write("robots.txt", robots)
    # page list for review
    with open(os.path.join(ROOT, "_src", "pages.txt"), "w") as fh:
        for p in PAGES:
            fh.write(f"{'NEW ' if p['new'] else 'KEPT'}  /{p['path']}  |  {p['title']}\n")
    print(f"built {len(PAGES)} pages (PREVIEW={PREVIEW})")

if __name__ == "__main__":
    import sys
    sys.path.insert(0, os.path.dirname(__file__))
    import build as _b  # run inside the importable module so pages.py shares PAGES
    _b.build()
