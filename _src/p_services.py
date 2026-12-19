"""Service pages. Copy is the snapshot copy, cleaned up (typos, the Southport copy-paste on the
Wilmington page, 'estimate' -> Waterfront Consultation per David's rule)."""
from build import *  # noqa

W = "marine-construction-company-wilmington-nc/"
GALLERY_PAGES = None  # filled lazily


def _imgs(page):
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), "pageimgs.json")))
    skip = {"favicon.png", "LoganMarine_FINAL_Logo-2-1-1.png", "logan-cta.webp", "Marys-Favorites-20-web-or-mls-Salters-Haven-Marina-9.webp"}
    out = [f for f in d[page]["imgs"] if f in IMGS and f not in skip]
    return out


def svc_crumbs(name, parent=True):
    return ([(W, "Wilmington")] if parent else []) + [("", name)]


# ------------------------------------------------------------------ Wilmington money page
def wilmington():
    path = W
    body = (hero("Marine Construction Services in Wilmington, NC",
                 "Docks, piers, gazebos, boat lifts, bulkheads and marinas, engineered for your shoreline and built on driven pilings.",
                 "DSC_1379-scaled.webp", eyebrow="Marine Projects Built and Designed to Last", crumbs=[("", "Wilmington")])
            + trust()
            + sec('<div class="split"><div class="prose">'
                  "<h2>Built to handle the water, not just look good on day one</h2>"
                  "<p>If you own waterfront property in Wilmington or anywhere in New Hanover County and need a marine structure built to stand up to the elements, Logan Marine is here to help. "
                  "We specialize in driven pilings, floating docks, piers, boat lifts and gazebos tailored to your shoreline and engineered for strength.</p>"
                  "<p>We didn't set out to become the biggest marine contractor in the Wilmington area. We built our business on a single principle: do the job right the first time. "
                  "That's why Wilmington homeowners turn to Logan Marine when they want lasting, low-maintenance waterfront structures that perform year after year.</p>"
                  "</div><div class=\"media\">" + img("DSC_1006-scaled.webp", "Dock and gazebo built by Logan Marine in Wilmington, NC", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>")
            + sec(head2("Coastal dock builder services", "What we build",
                        "Whether you're starting from scratch or replacing an aging structure, Logan Marine handles the full range of marine builds.")
                  + service_cards(SERVICES[:8]), cls="sand")
            + sec('<div class="prose">'
                  "<p>Each structure is built to meet site-specific conditions, using premium materials and proven installation methods. We also build custom solutions for your shoreline, how you use the water and local conditions.</p>"
                  "<h2>Floating docks built for Carolina waters</h2>"
                  "<p>Our floating docks are designed to handle the conditions of the Cape Fear River, tidal flats and private marinas. We use AWPA-treated heavy timbers, 316-grade stainless steel fasteners and industry-approved anchoring methods to keep them sound through every season. "
                  f'Whether you need a single-family canoe launch or a commercial access point, see our <a href="@/{W}floating-docks/">floating dock</a> options.</p>'
                  "<h2>Driven piling installation in Wilmington, NC</h2>"
                  "<p>As an experienced pile driving contractor, we install deep foundation pilings to support piers, boardwalks and marine platforms. Our custom-built steel barge lets us safely drive pilings in soft or shifting coastal soils, helping prevent structural movement from flooding, wave action or settling. "
                  f'If you\'re building a new dock or pier in Wilmington, <a href="@/{W}driven-pilings/">driven pilings</a> give you the foundation you need.</p>'
                  "<h2>Boat lifts, jet ski lifts and commercial lifts</h2>"
                  f'<p>From residential jet ski lifts to yacht and commercial lift systems, we install a wide range of <a href="@/{W}custom-lift-solutions/">lift systems</a>. Each lift is configured to match your vessel size, dock layout and how you use it, and every installation is backed by our marine repair services.</p>'
                  "<h2>Dock and pier construction with custom features</h2>"
                  f'<p>Our <a href="@/docking-facilities/">dock and pier construction</a> blends coastal engineering with clean design. We use marine-grade wood, concealed hardware and pre-drilled decking for lasting performance. Add fish cleaning stations, lighting and safety rails to finish your waterfront setup.</p>'
                  f'<p>Want a gazebo on your dock or pier? Our team builds <a href="@/{W}piers-gazebos/">custom gazebos</a> that add shade and curb appeal and stand up to Wilmington\'s coastal conditions.</p>'
                  "<h2>Storm damage and marine repair</h2>"
                  "<p>Storms can leave your dock, pier or bulkhead compromised. Logan Marine provides full-service marine repairs to restore your structures after severe weather, flooding or age-related wear. We repair or replace:</p>"
                  + checks(["Broken or rotted decking", "Damaged pilings and support beams", "Boat lifts, gangways and dock connections", "Electrical elements and fixtures"])
                  + f'<p>From minor dock repair to major structural restoration, see our <a href="@/dock-deck-repairs-southeastern-nc/">dock and deck repair</a> services.</p>'
                  "<h2>Related services</h2>"
                  f'<p>Logan Marine also builds <a href="@/bulkheads/">bulkheads and seawalls</a>, <a href="@/docking-facilities/">docking facilities and commercial docks</a>, <a href="@/marinas/">marinas</a>, and <a href="@/bridges/">marine bridges</a> and <a href="@/boardwalks/">boardwalks</a>.</p>'
                  + price_callout() + "</div>")
            + sec(head2("Serving Wilmington, NC and coastal New Hanover County", "Where we work",
                        "We serve homeowners, businesses and developers throughout Wilmington and the surrounding area, including the Cape Fear River, Wrightsville Beach, Porters Neck and other coastal neighborhoods.")
                  + area_chips(W), cls="white")
            + sec(head2("What Wilmington customers say", "Reviews") + quotes(["hadel", "brian"]), cls="sand")
            + cta_band("Ready to get started?", "Tell us about your next marine construction project. Let's build something that will stand the test of time. Most Waterfront Consultations happen at our Wilmington office, so you can see finished docks a few minutes away and leave with a real number."))
    page(path, "Marine Construction Company in Wilmington, NC | Logan Marine",
         "If you live or own property in Wilmington, NC and want to install a new pier or boat lift or need repairs for your marina, contact Logan Marine at 910.319.7690",
         body, schema=[service_schema("Marine Construction", path, "Docks, piers, gazebos, boat lifts, floating docks, driven pilings, bulkheads and marinas in Wilmington, NC.", "Wilmington")],
         og_image="DSC_1379-scaled.webp", crumbs=[("", "Wilmington")])


# ------------------------------------------------------------------ Piers & gazebos
PIERS_FAQ = [
    ("Do I need a permit to build a pier or gazebo in Wilmington?", "<p>Yes. Most piers and covered structures in coastal areas require permits from the North Carolina Division of Coastal Management (CAMA) and sometimes the U.S. Army Corps of Engineers. We manage permitting as part of your project.</p>"),
    ("What materials do you use for piers and gazebos?", "<p>We use pressure-treated lumber, marine-grade hardware, stainless fasteners and weather-resistant roofing options. Materials are selected based on location, design and expected exposure to sun, salt and tides.</p>"),
    ("Can my gazebo be built on an existing dock?", f'<p>In many cases, yes, provided the dock has the proper structural support. We can inspect your current setup and let you know if you need extra <a href="@/{W}driven-pilings/">driven pilings</a> or reinforcement.</p>'),
    ("How long does construction take?", "<p>Simple piers may be completed in a week, while larger or more customized builds with roofing, railings or lighting may take longer. Weather, permitting and site access also affect the timeline.</p>"),
    ("Can you add utilities or lighting to my structure?", "<p>Yes. We can coordinate utility runs, solar or wired lighting, water access and more. Just let us know during the design phase.</p>"),
]


def piers():
    path = W + "piers-gazebos/"
    body = (hero("Custom Piers and Gazebos in Wilmington, NC", "Durable, beautiful waterfront structures built to last, on a driven-piling foundation.",
                 "02_Bald-Eagle-scaled.webp", eyebrow="Piers &amp; Gazebos", crumbs=svc_crumbs("Piers & Gazebos"))
            + trust()
            + sec('<div class="split"><div class="prose">'
                  "<h2>A structure that lets you enjoy the water</h2>"
                  "<p>Your waterfront property deserves more than just a view. It deserves a structure that lets you enjoy it to the fullest. At Logan Marine, we design and build custom piers and gazebos for homeowners, boaters and commercial property owners across Wilmington, NC and surrounding areas. From fishing piers to shaded entertainment spaces, we build marine-grade structures with built-in function.</p>"
                  f'<p>Every project is backed by deep local knowledge, quality materials and proven construction practices. When needed, we start with professionally installed <a href="@/{W}driven-pilings/">driven pilings</a> for a rock-solid foundation.</p>'
                  "</div><div class=\"media\">" + img("DSC_0953-scaled.webp", "Covered gazebo at the end of a pier built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>")
            + sec('<div class="split rev"><div class="prose">'
                  "<h2>Why build a custom pier or gazebo?</h2>"
                  "<p>Whether you're improving a private dock or developing a public marina, a well-built pier or gazebo adds value, utility and enjoyment to any coastal property. We design structures that stand up to the elements while blending into their surroundings. With options for shade, seating, storage and safety, your structure becomes a destination, not just an addition.</p>"
                  + checks(["Fishing and boating access", "Covered shade for entertaining or relaxing", "Custom railings, lighting and benches", "ADA-accessible design options available", "Permitted, engineered and built for long-term use"])
                  + "</div><div class=\"media\">" + img("Iris-Way-1-scaled.webp", "Twin gazebos on a pier built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>", cls="sand")
            + sec('<div class="prose"><h2>Types of structures we build</h2></div>'
                  '<div class="defs">'
                  '<div class="def"><h3>Residential fishing piers</h3><p>Ideal for rivers, sounds and tidal creeks.</p></div>'
                  '<div class="def"><h3>Covered gazebos</h3><p>Add shade and charm to your existing or new dock.</p></div>'
                  '<div class="def"><h3>Walkways and access platforms</h3><p>Safe, sturdy entry to your boats or lifts.</p></div>'
                  '<div class="def"><h3>Commercial access structures</h3><p>Built to code for ferry terminals, marinas and resorts.</p></div></div>'
                  '<div class="prose">'
                  f'<p>See more in the <a href="@/docking-facilities/">pier and gazebo gallery</a>. Our piers and gazebos are often built on <a href="@/{W}driven-pilings/">driven pilings</a> for superior stability, especially where tide shifts, storms or deeper water are a factor. '
                  f'Pair your new pier or gazebo with a <a href="@/{W}floating-docks/">floating dock</a> for easier access, or add one of our <a href="@/{W}custom-lift-solutions/">custom lift solutions</a> for jet skis, boats and PWCs.</p>'
                  + price_callout("See a ballpark for your pier and gazebo", "Pick a layout, set your pier length and add a gazebo, lift or railings. Your ballpark price comes by email.")
                  + "</div>")
            + sec('<div class="prose"><h2>Built for Wilmington\'s conditions</h2>'
                  "<p>From the Cape Fear River to the Intracoastal Waterway, building on the coast means understanding local conditions. Logan Marine brings deep experience with Wilmington's shoreline, permitting process and weather. We handle everything from site prep to final inspection:</p>"
                  + checks(["Design and layout consultation", "Permitting and regulatory compliance", "Driven pile foundation installation", "Construction using marine-grade materials"])
                  + "<p>We serve:</p>" + area_chips() + "</div>", cls="white")
            + sec(head2("FAQs about piers and gazebos in Wilmington, NC", "Questions") + faq_block(PIERS_FAQ), cls="sand")
            + sec(head2("From a customer", "Reviews") + quotes(["brian"]))
            + cta_band("Let's build something that lasts", "From private fishing piers to fully custom gazebos, Logan Marine delivers quality you can see and strength you can feel. Let's build a space that connects you to the water."))
    page(path, "Custom Piers & Gazebos Wilmington NC | Logan Marine",
         "Custom pier and gazebo construction in Wilmington, NC by Logan Marine. 200+ waterfront jobs and building on the Cape Fear coast since 2013.",
         body, schema=[service_schema("Pier and Gazebo Construction", path, "Custom piers, platforms and covered gazebos on driven pilings in Wilmington, NC.", "Wilmington"), faq_schema(PIERS_FAQ)],
         og_image="02_Bald-Eagle-scaled.webp", crumbs=svc_crumbs("Piers & Gazebos"))


# ------------------------------------------------------------------ Floating docks
FLOAT_FAQ = [
    ("Do floating docks require a permit in NC?", "<p>Most floating dock projects require a permit from the NC Division of Coastal Management (CAMA) and in some cases the U.S. Army Corps of Engineers. Requirements depend on the waterbody, the size of the structure and how close you are to coastal wetlands. Logan Marine manages the permitting process as part of the project.</p>"),
    ("Can a floating dock withstand storms?", "<p>When properly anchored and designed for the site, yes. In some cases, floating dock systems can be disconnected and removed ahead of major weather, an option fixed docks don't have. We'll recommend the right anchoring approach for your exposure.</p>"),
    ("Do I need pilings for a floating dock?", "<p>In most cases on coastal NC waterways, yes. Spud poles or anchoring systems can work in calm, protected water with stable bottoms, but pilings provide the most reliable hold in tidal and storm-exposed conditions. We inspect your site before making a recommendation.</p>"),
    ("How long does floating dock installation take?", "<p>Smaller residential systems can be installed in a few days once permits are secured. Larger or more complex builds depend on site access, layout and weather. We'll give you a realistic timeline at the consultation.</p>"),
    ("Can you repair an existing floating dock?", '<p>Yes. See our <a href="@/dock-deck-repairs-southeastern-nc/">dock and deck repair services</a> for floating dock repair, float tank replacement, hardware replacement and gangway repair.</p>'),
]


def floating():
    path = W + "floating-docks/"
    body = (hero("Floating Docks in Wilmington, NC", "Storm-ready, tide-friendly dock systems for coastal living.",
                 "Marys-Favorites-23-web-or-mls-Salters-Haven-Marina-12.webp", eyebrow="Floating Docks", crumbs=svc_crumbs("Floating Docks"))
            + trust()
            + sec('<div class="split"><div class="prose">'
                  "<h2>Stays usable at every tide</h2>"
                  "<p>A fixed dock works well in stable water. On the tidal creeks, rivers and shorelines throughout Wilmington and the surrounding coast, water levels shift constantly: with the tide, with storm surge and with the seasons. A floating dock stays accessible through all of it. It rises and falls with the water, puts no rigid stress on its anchoring system, and in most cases can be disconnected and pulled ahead of a major storm. For a lot of waterfront properties in this area, it's simply the right call.</p>"
                  "<p>Logan Marine designs and installs custom floating boat docks for homes, commercial marinas and waterfront businesses throughout the Wilmington region. Every system is engineered for the conditions at your site: water depth, current, wind exposure, tidal range and storm surge risk.</p>"
                  "</div><div class=\"media\">" + img("docking122.webp", "Floating dock with boat lifts built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>")
            + sec(head2("Floating dock systems we build", "Options")
                  + '<div class="defs">'
                  '<div class="def"><h3>Residential floating docks</h3><p>Single-family floating docks for homes on tidal creeks, rivers, canals and sound-front lots. Sized for your shoreline and how you use it: a kayak launch, a boat slip or a full floating platform with a lift.</p></div>'
                  f'<div class="def"><h3>Floating boat docks</h3><p>Anchored with driven pilings or spud poles depending on site conditions. We size slip width, freeboard height and cleat placement for the boat that will actually use the dock.</p></div>'
                  f'<div class="def"><h3>Jet ski and PWC floating docks</h3><p>Low-profile floating platforms and drive-on PWC docks, integrated with our lift systems when storing out of the water is the priority.</p></div>'
                  f'<div class="def"><h3>Marinas and commercial properties</h3><p>Modular floating systems for commercial marinas, waterfront HOAs, boat launches and municipal access points, including multi-slip layouts and gangways.</p></div>'
                  '<div class="def"><h3>Gangways and floating walkways</h3><p>Aluminum gangways and floating walkway connections between fixed structures and floating docks, hinged for tidal movement and rated for your foot traffic and loads.</p></div>'
                  '</div>'
                  f'<p class="prose">See our <a href="@/{W}driven-pilings/">driven piling services</a> for the foundation work behind every dock we build, our <a href="@/{W}custom-lift-solutions/">lift solutions</a>, and our <a href="@/marinas/">marina construction</a> work.</p>', cls="sand")
            + sec('<div class="split rev"><div class="prose">'
                  "<h2>How we build floating docks</h2>"
                  "<p>Logan Marine builds floating dock systems using high-strength aluminum frames, composite decking, stainless steel hardware and premium polyethylene flotation. No nails: 316-grade stainless steel fasteners throughout. Every system is rated for saltwater splash zones and coastal storm conditions.</p>"
                  "<p>Anchoring is site-specific. For most installations on rivers and tidal creeks, we drive pilings using our marine pile driving barge, the same equipment and process we use for all Logan Marine foundation work. For calmer, protected water, spud pole or anchor systems are assessed based on depth and bottom conditions. We'll tell you which approach is right for your site, not which is easiest to install.</p>"
                  "<p>Water depth, wind exposure, current and storm surge risk all go into the design before a single component is ordered.</p>"
                  "</div><div class=\"media\">" + img("1-web-or-mls-Salters-Haven-Marina-8.webp", "Floating marina docks built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>"
                  + price_callout("Not sure if floating or fixed is right?", "Get a ballpark by email first, or book a Waterfront Consultation and we'll walk through your shoreline and the options."))
            + sec('<div class="prose"><h2>Floating dock service area</h2>'
                  "<p>Logan Marine installs floating dock systems throughout Wilmington, NC and the surrounding coast: tidal creeks near Masonboro Sound, channels along the Intracoastal Waterway, Brunswick River and Cape Fear River frontage in Leland, and shorefront properties in Wrightsville Beach, Carolina Beach, Topsail Beach and Southport. If you're on the water in Brunswick, New Hanover or Pender County, give us a call.</p></div>"
                  + area_chips(), cls="white")
            + sec(head2("Floating dock FAQ", "Questions") + faq_block(FLOAT_FAQ), cls="sand")
            + cta_band())
    page(path, "Floating Dock Construction in Wilmington, NC | Logan Marine",
         "Logan Marine designs and installs floating docks in Wilmington NC and nearby coastal areas. Durable, storm-ready solutions for changing water levels.",
         body, schema=[service_schema("Floating Dock Construction", path, "Residential and commercial floating docks, gangways and PWC docks in Wilmington, NC.", "Wilmington"), faq_schema(FLOAT_FAQ)],
         og_image="Marys-Favorites-23-web-or-mls-Salters-Haven-Marina-12.webp", crumbs=svc_crumbs("Floating Docks"))


# ------------------------------------------------------------------ Lifts
LIFT_FAQ = [
    ("Do I need a lift if I already have a dock?", "<p>If you want to keep your boat out of the water to prevent fouling, corrosion and wear, a lift is highly recommended. It also makes launching and maintenance easier.</p>"),
    ("Can you install a lift on my existing dock?", f'<p>In many cases, yes. We check whether your dock structure can support a lift. If not, we can retrofit it or drive new <a href="@/{W}driven-pilings/">pilings</a> for the system.</p>'),
    ("How do I choose between a cradle lift and an elevator lift?", "<p>Cradle lifts are great for open piling setups with front or rear water access. Elevator lifts are better when pilings can't be used or side-mount access is needed. We'll help you choose based on your site.</p>"),
    ("Are your lift systems remote-controlled?", "<p>We offer both manual and remote-control lift options. We also install power units, solar systems and safety stop features on request.</p>"),
    ("How long does a boat lift installation take?", "<p>Most single-lift systems take 1 to 3 days to install once permits and materials are ready. More complex systems may take longer depending on dock access and tides.</p>"),
]


def lifts():
    path = W + "custom-lift-solutions/"
    body = (hero("Custom Boat &amp; Jet Ski Lift Solutions in Wilmington, NC", "Protect your boat with a durable lift system built for your dock and your shoreline.",
                 "docking28.webp", eyebrow="Boat &amp; Jet Ski Lifts", crumbs=svc_crumbs("Boat & Jet Ski Lifts"))
            + trust()
            + sec('<div class="split"><div class="prose">'
                  "<h2>Get your boat out of the salt water</h2>"
                  "<p>If you own a boat, jet ski or personal watercraft in coastal North Carolina, a lift is a necessity. Logan Marine provides fully custom lift solutions for waterfront homeowners, commercial docks and marina operators across Wilmington and surrounding communities. Our lifts protect your investment, make launching easier and extend the life of your boat in salt water.</p>"
                  '<p>From simple cradle lifts to large elevator lifts and low-profile jet ski ports, we design every setup around your boat, your dock and your shoreline. Logan Marine is a Golden Boat Lift dealer. Browse the <a href="@/docking-facilities/">gallery</a> to see recent lift installations.</p>'
                  "</div><div class=\"media\">" + img("bd11-1.jpg", "Center console boat on a lift built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>")
            + sec(head2("Our lift capabilities", "Options")
                  + '<div class="defs">'
                  '<div class="def"><h3>Cradle boat lifts</h3><p>Ideal for center consoles, pontoons and bowriders.</p></div>'
                  '<div class="def"><h3>Elevator lifts</h3><p>When side-mount access or limited pilings are a concern.</p></div>'
                  '<div class="def"><h3>Jet ski and PWC lifts</h3><p>Low-profile, drive-on or vertical models for one or more craft.</p></div>'
                  '<div class="def"><h3>Yacht lifts</h3><p>Custom heavy-duty systems for larger vessels.</p></div>'
                  '<div class="def"><h3>Combination systems</h3><p>Multi-slip lifts for families or commercial rental operations.</p></div>'
                  '<div class="def"><h3>Add-ons</h3><p>Aluminum walkways, boarding platforms, power units, remote controls and canopies.</p></div>'
                  "</div>", cls="sand")
            + sec('<div class="split rev"><div class="prose">'
                  "<h2>Built for Wilmington's marine conditions</h2>"
                  "<p>Salt water, tides and storm surge all take a toll on lift systems that aren't installed properly. Logan Marine selects marine-grade lift materials and matches the structure to your shoreline. Whether you're tucked along a protected creek or on open water, we make sure your lift can handle the environment.</p>"
                  f'<p>Many of our lift projects are anchored on <a href="@/{W}driven-pilings/">driven pilings</a> for added stability. For floating dock owners, we can integrate <a href="@/{W}floating-docks/">floating docks</a> or platforms that support lifts safely. We also build <a href="@/{W}piers-gazebos/">custom piers and gazebos</a> that go with your lift.</p>'
                  "</div><div class=\"media\">" + img("docking26.webp", "Boat lift and covered dock built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>"
                  + price_callout("Adding a lift to a new dock?", "Choose a layout, set your pier length and add a boat lift. Your ballpark price comes by email."))
            + sec('<div class="prose"><h2>Serving Wilmington and the surrounding coast</h2><p>We provide custom lift design and installation throughout the coastal Cape Fear region, including:</p></div>' + area_chips(), cls="white")
            + sec(head2("FAQs about custom boat and jet ski lifts", "Questions") + faq_block(LIFT_FAQ), cls="sand")
            + cta_band("Get started with a custom lift", "Logan Marine builds lift systems around your boat, your dock and Wilmington's marine environment. Let's talk about yours."))
    page(path, "Custom Boat & Jet Ski Lifts Wilmington NC | Logan Marine",
         "Logan Marine designs and installs custom boat lifts, jet ski lifts, and PWC platforms in Wilmington NC. Lift systems tailored to your watercraft and property.",
         body, schema=[service_schema("Boat Lift Installation", path, "Cradle, elevator, PWC and yacht lift systems in Wilmington, NC.", "Wilmington"), faq_schema(LIFT_FAQ)],
         og_image="docking28.webp", crumbs=svc_crumbs("Boat & Jet Ski Lifts"))


# ------------------------------------------------------------------ Driven pilings
PILE_FAQ = [
    ("What are driven pilings used for in marine construction?", "<p>Driven pilings support docks, piers, boat lifts and other waterfront structures. They're hammered deep into the ground for long-term stability and resistance to erosion and movement.</p>"),
    ("Do I need a permit for pile driving in Wilmington, NC?", "<p>Yes. Most piling projects in coastal or navigable waters require permits from the North Carolina Division of Coastal Management and possibly the U.S. Army Corps of Engineers. Logan Marine guides clients through the permitting process.</p>"),
    ("What kind of pilings do you install? Wood, concrete, or composite?", "<p>We install treated timber, concrete and composite pilings, depending on your project's structural needs, water depth and exposure. We'll help you choose the best option.</p>"),
    ("How deep do pilings need to go in Wilmington?", "<p>It depends on the seabed and what the structure will be used for. In marine construction, pilings can range from 4 to 15 feet below the mudline to bear the load properly. We assess soil conditions before every install.</p>"),
    ("How long does it take to install pilings?", "<p>A standard residential pile driving project can take 1 to 3 days, depending on access and scope. Larger or commercial projects take longer. We'll give you a clear timeline during your consultation.</p>"),
]


def pilings():
    path = W + "driven-pilings/"
    body = (hero("Driven Pilings in Wilmington, NC", "Marine-grade pile driving for strong, stable waterfront construction.",
                 "2299706115673729962_14087712284.webp", eyebrow="Driven Pilings", crumbs=svc_crumbs("Driven Pilings"))
            + trust()
            + sec('<div class="split"><div class="prose">'
                  "<h2>It all starts with the foundation</h2>"
                  "<p>Building on or near the water in coastal North Carolina takes a sturdy foundation, and that means driven pilings. Logan Marine specializes in pile driving for residential and commercial marine structures throughout Wilmington, NC and surrounding areas.</p>"
                  "<p>Whether you're installing a new dock, lift, pier or boathouse, our driven piling systems are built to last. We understand local soil conditions, tides, permitting requirements and storm exposure, so your foundation carries the weight of your structure.</p>"
                  "<p>We drive piles with a marine pile driving barge built from steel for deep foundation work, at up to 10,000 ft/lbs of energy in every blow. Engineered bearing capacities can be provided on request using blow count data. Every timber piling we install is wrapped to protect it against marine borers.</p>"
                  "</div><div class=\"media\">" + img("2517729063800904454_14087712284.webp", "Logan Marine excavator driving pilings from the barge", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>")
            + sec(head2("What we install", "Foundations for")
                  + '<div class="defs">'
                  f'<div class="def"><h3>Dock foundations</h3><p>For fixed and <a href="@/{W}floating-docks/">floating dock</a> systems.</p></div>'
                  f'<div class="def"><h3>Boat lift support</h3><p>Including <a href="@/{W}custom-lift-solutions/">custom boat lifts</a> like cradle and elevator lifts.</p></div>'
                  '<div class="def"><h3>Piers and platforms</h3><p>Residential fishing piers, walkways and access platforms.</p></div>'
                  f'<div class="def"><h3>Gazebos and shade structures</h3><p>Durable foundation piles for <a href="@/{W}piers-gazebos/">covered areas</a>.</p></div>'
                  '<div class="def"><h3>Bulkheads and seawalls</h3><p>Reinforced protection for waterfront erosion control.</p></div>'
                  '<div class="def"><h3>Commercial projects</h3><p>Marina expansions, ferry access points and public waterfront infrastructure.</p></div>'
                  "</div>", cls="sand")
            + sec('<div class="prose"><h2>Local expertise you can count on</h2>'
                  "<p>Wilmington's coastal environment comes with shifting sediment, strong tidal currents and storm risk. That's why you need a marine contractor who knows the terrain. Logan Marine has worked extensively throughout New Hanover County, including Wrightsville Beach, Carolina Beach and Masonboro Sound. We handle every part of the job:</p>"
                  + checks(["Site prep and pile layout", "Coordination with engineers and surveyors", "Local permitting and compliance", "Timely, professional installation"])
                  + "<h2>Get started today</h2><p>Whether you're planning a small dock or a multi-slip pier, it all starts with the right foundation. Let Logan Marine help you build it the right way: strong, secure and ready for whatever the water brings.</p>"
                  + "<h3>Galleries</h3>" + chips([("bridges/", "Bridges"), ("marinas/", "Marinas"), ("docking-facilities/", "Boat docks"), ("bulkheads/", "Bulkheads"), (W + "floating-docks/", "Floating docks"), ("boardwalks/", "Boardwalks"), (W + "piers-gazebos/", "Piers and gazebos")])
                  + "</div>")
            + sec(head2("FAQs about driven pilings in Wilmington, NC", "Questions") + faq_block(PILE_FAQ), cls="sand")
            + sec('<div class="prose"><h2>Serving Wilmington and beyond</h2><p>Logan Marine provides driven piling services in:</p></div>' + area_chips(), cls="white")
            + cta_band("Ready to get started?", "Book a Waterfront Consultation and we'll help you build on solid ground from the start."))
    page(path, "Driven Pilings in Wilmington, NC | Logan Marine",
         "Logan Marine provides marine contractor and construction services, including driven pilings, in Wilmington NC. Contact us today for your structural needs!",
         body, schema=[service_schema("Pile Driving", path, "Hammer-driven timber, concrete and composite pilings for docks, piers, lifts and bulkheads in Wilmington, NC.", "Wilmington"), faq_schema(PILE_FAQ)],
         og_image="2299706115673729962_14087712284.webp", crumbs=svc_crumbs("Driven Pilings"))


# ------------------------------------------------------------------ Dock repair
REPAIR_FAQ = [
    ("How do I know if my dock needs repair or full replacement?", "<p>Repair is usually the right call for isolated problems: a few rotted boards, one failing piling, corroded hardware. If there's widespread piling failure, major movement in the structure, or subframe rot below the waterline, replacement may be more cost-effective long-term. We'll give you a straight answer after the inspection, not a sales pitch.</p>"),
    ("Does homeowner's insurance cover dock damage in NC?", "<p>Often yes, especially for storm damage. The specifics depend on your policy and the cause of damage. We can provide detailed repair documentation to support your claim if you're going through insurance.</p>"),
    ("How long does a dock repair take?", "<p>Board replacements and hardware repairs are typically a one-day job. Full piling replacements and structural rebuilds run 3 to 7 days depending on scope, water conditions and permitting. We'll give you a realistic timeline at the consultation.</p>"),
    ("Do dock repairs in NC require a permit?", "<p>Minor repairs that don't change the footprint are usually exempt from CAMA permitting. Piling replacement and any structural expansion typically require permits from the NC Division of Coastal Management. Logan Marine manages the permitting process as part of the job.</p>"),
]


def repair():
    path = "dock-deck-repairs-southeastern-nc/"
    body = (hero("Dock Repair in Wilmington NC", "Boat docks, floating docks, piers and decks repaired from the pilings up.",
                 "2287429655235903746_14087712284.webp", eyebrow="Dock &amp; Deck Repair", crumbs=[("", "Dock & Deck Repair")], ctas="book")
            + trust()
            + sec('<div class="prose">'
                  "<p class=\"lead\">Docks in coastal North Carolina take a beating. Salt air, storm surge, tides and boat wakes combine in ways that wear down pilings, rot deck boards and loosen hardware faster than most people expect.</p>"
                  "<p>At Logan Marine, we repair and rebuild boat docks, floating docks, piers and decks across Wilmington and the surrounding coast, and we've handled enough jobs to know the difference between a dock that needs a few boards replaced and one that needs to come out at the pilings.</p></div>")
            + sec(head2("Dock and deck repair services", "What we fix")
                  + '<div class="defs">'
                  f'<div class="def"><h3>Dock piling repair and replacement</h3><p>Piling failure is the most common reason a dock becomes unsafe. We check your pilings above and below the waterline on every job. Rot often starts below the surface long before you can see it from the dock. When replacement is needed, we use our marine pile driving barge to drive new pressure-treated or composite pilings to the correct depth, and we document bearing capacity with blow count data on request.</p></div>'
                  '<div class="def"><h3>Dock board and deck surface replacement</h3><p>Boards can look fine from a distance and still be compromised underneath. We replace individual boards or full deck surfaces using marine-grade lumber, composite or hardwood depending on the site, fastened with 316 stainless steel screws. No nails.</p></div>'
                  f'<div class="def"><h3>Floating dock repair</h3><p>Floating docks handle tides well, but the hardware that holds them in place wears out. We repair and rebuild float systems including polyethylene float tanks, connection hardware, gangways and anchor systems, from small residential floats to commercial marina finger piers.</p></div>'
                  '<div class="def"><h3>Boat lift service and installation</h3><p>Logan Marine is a Golden Boat Lift dealer and installs the full lineup, from jet ski lifts to yacht and commercial systems. We also service existing lifts: cables, motors, bunks, canopies and electrical. Got a new boat that doesn\'t fit your current lift? We can reconfigure it.</p></div>'
                  '<div class="def"><h3>Bulkhead and seawall repair</h3><p>Dock damage is often connected to a failing bulkhead. If your seawall is cracking, leaning or letting material wash through, it puts pressure on everything connected to it. We assess the full waterfront structure, not just the dock surface.</p></div>'
                  '<div class="def"><h3>Dock inspection</h3><p>Not sure what you\'re dealing with? Start here. We assess both the structure above the waterline and the substructure before recommending any repairs. You\'ll get a written scope of work before a single board gets pulled.</p></div>'
                  "</div>"
                  f'<p class="prose">Related: <a href="@/{W}driven-pilings/">driven piling services</a>, <a href="@/{W}floating-docks/">new floating dock systems</a>, <a href="@/bulkheads/">bulkhead and seawall services</a>.</p>', cls="sand")
            + sec('<div class="split"><div class="prose">'
                  "<h2>Our dock repair process</h2>"
                  "<p>Every repair starts with a thorough structural assessment, including the condition of everything below the water's surface. If the pilings need replacing, we remove the deck or dock platform before driving new pilings. Loose foundation piles are one of the most common causes of structural failure, so we use a marine pile driving barge to make sure your pilings are solid. With the deck off, we also repair dry rot and damage from marine life.</p>"
                  "<p>We replace bumpers and rails worn down by sun and rust, since without them your boat isn't properly protected. We use PVC wraps to guard your pilings against worms, and 316-grade stainless steel screws instead of nails so the repair holds up to the next big storm.</p>"
                  "<h2>Repaired to last</h2>"
                  f'<p>We don\'t just build to last, we repair to last. For new construction, including docks, <a href="@/docking-facilities/">docking facilities</a>, <a href="@/marinas/">marinas</a> or full waterfront builds, our construction team handles those from the ground up.</p>'
                  "</div><div class=\"media\">" + img("2298346137473784570_14087712284.webp", "Dock rebuild in progress by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>")
            + sec('<div class="prose"><h2>Dock repair service area</h2>'
                  "<p>Logan Marine repairs boat docks, floating docks and marine structures throughout Wilmington, NC and the surrounding coast, including Wrightsville Beach, Carolina Beach, Topsail Beach, Southport, Figure Eight Island, Hampstead, Surf City, Kure Beach, Oak Island and Leland. If you're on the water in Brunswick, New Hanover or Pender County, give us a call.</p></div>"
                  + area_chips(), cls="white")
            + sec(head2("Dock repair FAQ", "Questions") + faq_block(REPAIR_FAQ), cls="sand")
            + cta_band("Get your dock looked at", "Call or text us about the damage, or book a Waterfront Consultation. We'll tell you plainly whether it's a repair or a rebuild."))
    page(path, "Boat Dock & Deck Repair in Wilmington, NC | Logan Marine",
         "Expert dock repair services in Wilmington NC. We repair floating docks, gazebos, boat lifts, piers, and pilings.",
         body, schema=[service_schema("Dock Repair", path, "Dock, deck, piling, floating dock, lift and bulkhead repair in Wilmington and southeastern NC."), faq_schema(REPAIR_FAQ)],
         og_image="2287429655235903746_14087712284.webp", crumbs=[("", "Dock & Deck Repair")])


# ------------------------------------------------------------------ Bulkheads (gallery + expanded copy)
BULK_FAQ = [
    ("How do I know if my bulkhead needs repair or full replacement?", "<p>Signs that repair may be enough: minor surface cracking, isolated corrosion on tie rods, small gaps in the sheeting. Signs that replacement is likely needed: visible lean or bow in the wall, material washing through the sheeting, settlement behind the wall, or a structure that's already been patched several times. We check the condition above and below the waterline before making a recommendation.</p>"),
    ("What kinds of bulkheads do you build?", "<p>We install vinyl sheet pile, concrete and timber bulkheads, chosen for the tidal and storm conditions at your property.</p>"),
    ("Do I need a permit for a bulkhead?", "<p>Bulkhead and seawall work on the coast generally falls under CAMA, administered by the NC Division of Coastal Management, and sometimes the U.S. Army Corps of Engineers. Logan Marine manages the permitting process as part of the job.</p>"),
    ("Why does my bulkhead matter for my dock?", "<p>Dock damage is often connected to a failing bulkhead. When the wall leans or lets material wash through, it puts pressure on everything connected to it. That's why we look at the whole waterfront, not just the thing you called about.</p>"),
]


def bulkheads():
    path = "bulkheads/"
    files = _imgs("bulkheads.html")
    body = (hero("Bulkheads", "Bulkhead and seawall construction and repair along the Cape Fear River, the ICWW and throughout coastal North Carolina.",
                 "Bulkhead-1-1.webp", eyebrow="Bulkheads &amp; Seawalls", crumbs=[("", "Bulkheads")], ctas="book")
            + trust()
            + sec('<div class="split"><div class="prose">'
                  "<h2>Stop the bank from moving</h2>"
                  "<p>Logan Marine builds and repairs both bulkheads and seawalls along the Cape Fear River, the ICWW and throughout coastal North Carolina, for homes, communities and commercial properties.</p>"
                  "<p>Shoreline erosion is a real structural concern on river-facing lots, sound-front property and tidal canals. Tides and boat wakes work on the bank constantly, and a bulkhead that was adequate ten years ago may be failing now without obvious signs above the waterline. Bulkhead failures tend to speed up once they start: a failing wall that gets through one storm season often doesn't survive the next.</p>"
                  "<p>If your bank is moving, deal with it before it becomes a foundation problem for everything above it.</p>"
                  "</div><div class=\"media\">" + img("2213605479593383889_14087712284.webp", "Salters Haven bulkhead under construction by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>")
            + sec(head2("Bulkhead and seawall work we do", "Services")
                  + '<div class="defs">'
                  '<div class="def"><h3>New bulkheads</h3><p>Vinyl sheet pile, concrete and timber bulkheads rated for tidal, channel-exposed and storm conditions.</p></div>'
                  '<div class="def"><h3>Bulkhead and seawall repair</h3><p>Cracking, leaning, tie rod corrosion and material washing through the sheeting. We assess above and below the waterline first.</p></div>'
                  '<div class="def"><h3>Commercial and community walls</h3><p>Larger shoreline projects for marinas and waterfront communities, like the Salters Haven bulkhead.</p></div>'
                  f'<div class="def"><h3>The whole waterfront</h3><p>Docks, piers and lifts tied into the new wall, built on <a href="@/marine-construction-company-wilmington-nc/driven-pilings/">driven pilings</a>.</p></div>'
                  "</div>", cls="sand")
            + sec(head2("Bulkhead project gallery", "Our work", "Real Logan Marine bulkhead and seawall projects. Tap any photo to enlarge.") + gallery(files, "Bulkhead built by Logan Marine", "gb", 24))
            + sec(head2("Bulkhead FAQ", "Questions") + faq_block(BULK_FAQ), cls="sand")
            + cta_band("Talk through your shoreline", "Book a Waterfront Consultation. Bring photos of your bank and wall, or we can look at your property. You'll get a straight answer on repair versus replacement."))
    page(path, "Bulkhead Construction & Seawall Repair Wilmington, NC | Logan Marine",
         "Browse Logan Marine\u2019s bulkhead gallery featuring residential and commercial shoreline protection solutions across North Carolina.",
         body, schema=[service_schema("Bulkhead and Seawall Construction", path, "Vinyl, concrete and timber bulkheads and seawall repair in coastal North Carolina."), faq_schema(BULK_FAQ)],
         og_image="Bulkhead-1-1.webp", crumbs=[("", "Bulkheads")])


# ------------------------------------------------------------------ Docking facilities
def docking():
    path = "docking-facilities/"
    files = [f for f in _imgs("docking-facilities.html") if f != "docking3.webp"]
    files = ["docking3.webp"] + files
    body = (hero("Docking Facilities", "Private docks, piers, gazebos, boat lifts and community docking facilities, all on driven pilings.",
                 "docking3.webp", eyebrow="Docks, Gazebos &amp; More", crumbs=[("", "Docking Facilities")])
            + trust()
            + sec('<div class="prose">'
                  "<h2>Design-build, from concept to completion</h2>"
                  "<p>Be it a private docking facility or a large-scale public marina, the planning stage shapes everything to come. We integrate functional layouts, good looks and value-focused design, with careful attention to Areas of Environmental Concern (AEC). Then we handle permits, mobilize our own equipment and crews, and build to the plan.</p>"
                  f'<p>Every dock starts with hammer-driven pilings wrapped against marine borers, AWPA salt-water-rated lumber and stainless fasteners. Read more on <a href="@/marine-construction-company-wilmington-nc/piers-gazebos/">piers and gazebos</a>, <a href="@/marine-construction-company-wilmington-nc/floating-docks/">floating docks</a> and <a href="@/marine-construction-company-wilmington-nc/custom-lift-solutions/">boat lifts</a>.</p>'
                  + price_callout() + "</div>")
            + sec(head2("Docks, gazebos and lifts we've built", "Gallery", f"{len(files)} photos of real Logan Marine projects. Tap any photo to enlarge.") + gallery(files, "Dock built by Logan Marine", "gd", 32), cls="sand")
            + cta_band())
    page(path, "Docks, Gazebos & More | Logan Marine Gallery",
         "View docking facility projects in Wilmington, NC, including docks, floating docks, boat lifts, & gazebos built for functionality and durability in coastal conditions.",
         body, schema=[service_schema("Dock Construction", path, "Private and community docks, piers, gazebos and boat lifts in southeastern North Carolina.")],
         og_image="docking3.webp", crumbs=[("", "Docking Facilities")])


# ------------------------------------------------------------------ Marinas
def marinas():
    path = "marinas/"
    files = _imgs("marinas.html")
    body = (hero("Marinas", "Marina construction and expansion on the southeastern North Carolina coast.",
                 "Marys-Favorites-20-web-or-mls-Salters-Haven-Marina-9.webp", eyebrow="Marina Construction", crumbs=[("", "Marinas")], ctas="book")
            + trust()
            + sec('<div class="split"><div class="prose">'
                  "<h2>Commercial-scale marine work</h2>"
                  "<p>Logan Marine specializes in projects that need driven pile foundations, including marinas, bridges, bulkheads, docking facilities and pedestrian crossings. Our marina work includes Salters Haven Marina, shown here.</p>"
                  f'<p>We build modular <a href="@/marine-construction-company-wilmington-nc/floating-docks/">floating dock systems</a> for commercial marinas, waterfront HOAs, boat launches and municipal access points, and work with developers and property managers on multi-slip layouts, gangways and floating piers. We also handle pile driving for marina expansions and public waterfront infrastructure.</p>'
                  "</div><div class=\"media\">" + img("1-web-or-mls-Salters-Haven-Marina-8.webp", "Salters Haven Marina built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>")
            + sec(head2("From a general contractor we worked for", "Reference") + quotes(["mcferrin"]), cls="sand")
            + sec(head2("Marina project gallery", "Our work", "Tap any photo to enlarge.") + gallery(files, "Marina built by Logan Marine", "gm", 24))
            + cta_band("Planning a marina or community dock?", "Book a Waterfront Consultation or call the office. We'll talk through the site, permitting and schedule."))
    page(path, "Marina Construction Wilmington NC | Logan Marine Gallery",
         "Marina construction gallery in Wilmington NC - custom marina builds, pile-driven structures, and durable waterfront solutions for commercial & private use.",
         body, schema=[service_schema("Marina Construction", path, "Marina construction, floating dock systems and pile driving for marinas in coastal North Carolina.")],
         og_image="Marys-Favorites-20-web-or-mls-Salters-Haven-Marina-9.webp", crumbs=[("", "Marinas")])


def boardwalks():
    path = "boardwalks/"
    files = _imgs("boardwalks.html")
    body = (hero("Boardwalks", "Waterfront boardwalks and river walks built on driven pile foundations.",
                 "Shallotte-riverwalk-scaled.webp", eyebrow="Boardwalk Construction", crumbs=[("", "Boardwalks")], ctas="book")
            + trust()
            + sec('<div class="prose">'
                  "<h2>Built for waterfront access and long-term use</h2>"
                  "<p>Logan Marine builds boardwalks and walkways for waterfront access, like the Shallotte River Walk. Boardwalks are one of the project types we specialize in because they depend on what we do best: driven pile foundations, salt-water-rated materials and careful layout through marsh and Areas of Environmental Concern.</p>"
                  '<p>Planning a community or commercial walkway? <a href="@/schedule-consultation/">Book a Waterfront Consultation</a> or call the office.</p></div>')
            + sec(head2("Boardwalk project gallery", "Our work", "Tap any photo to enlarge.") + gallery(files, "Boardwalk built by Logan Marine", "gw", 24)
                  + '<figure class="vid" style="max-width:520px;margin:28px auto 0"><video controls preload="none" playsinline poster="@/assets/img/video-capture-2992-480.webp"><source src="@/assets/video/boardwalk-edited.mp4" type="video/mp4"></video><figcaption>Boardwalk walkthrough</figcaption></figure>', cls="sand")
            + cta_band())
    page(path, "Coastal Boardwalk Projects NC | Logan Marine Gallery",
         "View completed boardwalk projects in Wilmington, NC designed for waterfront access, aesthetics, and long-term structural performance.",
         body, schema=[service_schema("Boardwalk Construction", path, "Waterfront boardwalks and river walks on driven pile foundations in coastal North Carolina.")],
         og_image="Shallotte-riverwalk-scaled.webp", crumbs=[("", "Boardwalks")])


def bridges():
    path = "bridges/"
    files = _imgs("bridges.html")
    body = (hero("Bridges", "Timber, pedestrian and vehicular bridge builds designed for long-term performance.",
                 "02-Use-this-in-Featured-Projects-Section-Malmo_2-s.jpg", eyebrow="Bridge Construction", crumbs=[("", "Bridges")], ctas="book")
            + trust()
            + sec('<div class="prose">'
                  "<h2>Bridges on driven pile foundations</h2>"
                  "<p>Logan Marine specializes in projects that require driven pile foundations, and bridges and pedestrian crossings are a big part of that work, including the vehicular bridge at Terrapin shown here.</p>"
                  '<p>Have a bridge or crossing project? <a href="@/schedule-consultation/">Book a Waterfront Consultation</a> or call the office to talk it through.</p></div>')
            + sec(head2("Bridge project gallery", "Our work", "Tap any photo to enlarge.") + gallery(files, "Bridge built by Logan Marine", "gr", 24), cls="sand")
            + cta_band())
    page(path, "Bridge Construction Wilmington NC | Logan Marine Gallery",
         "Explore our bridge construction projects in Wilmington, NC. Timber, pedestrian, and vehicular bridge builds designed for long-term performance.",
         body, schema=[service_schema("Bridge Construction", path, "Timber, pedestrian and vehicular bridges on driven pile foundations in North Carolina.")],
         og_image="02-Use-this-in-Featured-Projects-Section-Malmo_2-s.jpg", crumbs=[("", "Bridges")])


# ------------------------------------------------------------------ Services hub
def services():
    path = "services/"
    body = (hero("Our Services", "Marine construction for North Carolina waterfront owners: pile driving, bulkheads, floating docks, piers, gazebos and boat lifts.",
                 "Iris-Way-1-scaled.webp", eyebrow="What we do", crumbs=[("", "Services")])
            + trust()
            + sec(head2("Marine construction services", "What we do") + service_cards(cls=""), cls="sand")
            + sec('<div class="prose">'
                  "<p>Logan Marine provides marine construction for North Carolina property owners with a focus on pile driving, bulkheads, floating dock repair and construction, piers, gazebos and boat lifts. Our main goal is to design and build structurally sound marine projects that look good and stand up to the severe weather that is so common in southeastern North Carolina.</p>"
                  "<p>When it comes to marine construction, only the best will do. Our clients know that hiring us takes the risk out of the hiring decision. If your dock, pier, boat lift or gazebo has taken a beating and needs to be replaced, all we ask for is the chance to show you what we can do. We know what it takes to earn your trust, deliver the results you expect and remove the headaches people often have with marine construction projects.</p>"
                  '<p>Looking for a top-rated marine contractor near you in and around Wilmington, NC? Need storm repairs? <a href="@/dock-deck-repairs-southeastern-nc/">Start with our repair services</a>, or book a Waterfront Consultation below.</p>'
                  + price_callout() + "</div>")
            + sec(head2("Areas we serve", "Where we work") + area_chips(), cls="white")
            + cta_band())
    page(path, "North Carolina Marine Construction | Marine Repairs Wilmington",
         "Logan Marine 910.319.7690 provides marine construction services in NC with a focus on pile driving, floating docks, piers, boat lifts and gazebos.",
         body, schema=[{"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": SITE + "/" + p} for i, (p, n, *_r) in enumerate(SERVICES)]}],
         og_image="Iris-Way-1-scaled.webp", crumbs=[("", "Services")])


def register():
    services(); wilmington(); piers(); floating(); lifts(); pilings(); repair(); bulkheads(); docking(); marinas(); boardwalks(); bridges()
