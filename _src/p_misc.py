"""Home, company and info pages."""
from build import *  # noqa

W = "marine-construction-company-wilmington-nc/"


def steps():
    return ('<div class="steps">'
            '<div class="step"><div class="n">01</div><h3>Concepts &amp; contract</h3><p>Our team guides you through planning, from a private dock to a public marina. We work out a functional layout, good looks and value, with careful attention to Areas of Environmental Concern. Once the vision is clear, we give you detailed pricing and move to a contract.</p></div>'
            '<div class="step"><div class="n">02</div><h3>Planning &amp; permits</h3><p>Our in-house specialists and trusted partners plan every detail and coordinate with surveyors, designers, engineers and consultants so your project is properly scheduled and compliant with environmental rules. Once the design is final, we secure the permits.</p></div>'
            '<div class="step"><div class="n">03</div><h3>Execution &amp; delivery</h3><p>Equipment is mobilized, crews are deployed and the plan is built to spec. Near completion we run internal quality checks, then invite you for a final walkthrough to make sure the result matches your vision.</p></div>'
            "</div>")


def home():
    feats = [("bridges/", "Vehicular Bridge", "Terrapin", "02-Use-this-in-Featured-Projects-Section-Malmo_2-s.jpg"),
             ("marinas/", "Marina", "Salters Haven", "Marys-Favorites-20-web-or-mls-Salters-Haven-Marina-9.webp"),
             ("bulkheads/", "Bulkhead", "Salters Haven", "2213605479593383889_14087712284.webp"),
             ("docking-facilities/", "Docking Facility", "Colona", "docking1.webp"),
             ("boardwalks/", "River Walk", "Shallotte", "Shallotte-riverwalk-1-scaled.webp")]
    fhtml = '<div class="features">' + "".join(
        f'<a class="feature" href="@/{p}">{img(f, a + " " + b + " by Logan Marine", sizes="(min-width:900px) 20vw, 50vw", prefer=480)}<span><small>{esc(b)}</small>{esc(a)}</span></a>'
        for p, b, a, f in [(p, a, b, f) for p, a, b, f in feats]) + "</div>"
    body = (hero("Marine Construction Contractor in Wilmington, NC",
                 "Docks, piers, gazebos, boat lifts, bulkheads and marinas, built on hammer-driven pilings by our own crews.",
                 "DSC_0953-scaled.webp", eyebrow="Serving the Cape Fear coast since 2013", alt="Pier and covered gazebo built by Logan Marine near Wilmington, NC", tag=True)
            + strip() + trust() + clients()
            + sec(head2("What we build", "Services", "Residential and commercial marine construction across New Hanover, Brunswick, Pender and Onslow Counties.") + service_cards(SERVICES[:8])
                  + f'<p style="margin-top:22px"><a href="@/services/">See all services</a> &middot; <a href="@/marinas/">Marinas</a> &middot; <a href="@/boardwalks/">Boardwalks</a> &middot; <a href="@/bridges/">Bridges</a></p>', cls="sand")
            + sec('<div class="split"><div class="prose"><span class="eyebrow">Get My Price</span><h2>See a ballpark for your dock before you call</h2>'
                  "<p>Pick one of David's dock layouts, tell us about how long your pier needs to be, and add the options you want: gazebo, boat lift, railings. We'll email you a ballpark price. Prices are never shown on this site, because every lot is different.</p>"
                  "<p>When you're ready for a real number, book a Waterfront Consultation.</p>"
                  f'<div class="btn-row">{btn_price()}{btn_book(cls="btn btn-line")}</div></div>'
                  '<div class="media">' + img("Step-1-square.png", "Logan Marine dock layout drawing", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>", cls="white")
            + sec(head2("Featured projects", "Our work", "Our experience covers a broad range of commercial and residential work.") + fhtml
                  + f'<p style="margin-top:22px"><a href="@/docking-facilities/">Browse the full gallery</a> &middot; <a href="@/videos/">Watch project videos</a></p>')
            + sec('<div class="split rev"><div class="prose"><span class="eyebrow">Why choose Logan?</span><h2>Built on the foundation</h2>'
                  "<p>Backed by over 225,000 hours of combined experience, we strike the balance between looks, durability and value, delivering the most for our clients while building their vision.</p>"
                  + checks(["Pilings hammer-driven from our own steel barge, not jetted in",
                            "Pilings wrapped against wood-boring worms",
                            "AWPA salt-water lumber, bolts and 316 stainless screws. No nails",
                            "In-house crews on all structural work. No subcontractors",
                            "David Logan oversees every project",
                            "CAMA and Corps permitting handled for you"])
                  + f'<p><a href="@/how-to-find/">12 questions to ask any marine contractor</a></p></div>'
                  '<div class="media">' + img("2517729063800904454_14087712284.webp", "Logan Marine driving pilings from the barge", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>", cls="sand")
            + sec(head2("From design to done in three steps", "Engage us from the start", "From concept to completion, our design-build process keeps it simple.", center=True) + steps())
            + sec(head2("What customers say", "Testimonials", f"{GOOGLE_RATING} stars on Google.") + quotes(["hadel", "brian"]) + f'<p style="margin-top:22px"><a href="@/testimonials/">Read all testimonials</a></p>', cls="sand")
            + sec(head2("Marine construction across the NC coast", "Areas we serve", "Logan Marine serves waterfront property owners throughout the Wilmington area and the surrounding coast.") + area_chips(), cls="white")
            + cta_band())
    page("", "Logan Marine Wilmington | Marine Construction Contractor NC",
         "Wilmington, NC marine construction company specializing in docks, marinas, bulkheads, and pile driving - built with experience, quality, and safety.",
         body, og_image="DSC_0953-scaled.webp")


def about():
    body = (hero("About Us", "Founded by J. David Logan in 2013. Marine and upland construction along the southeast coast.", "DSC_1006-scaled.webp",
                 eyebrow="Logan Marine", size="sm", crumbs=[("", "About Us")], ctas="book")
            + trust()
            + sec('<div class="owner">' + f'<img src="@/assets/brand/david-logan-900.webp" srcset="@/assets/brand/david-logan-480.webp 480w, @/assets/brand/david-logan-900.webp 900w" sizes="(min-width:900px) 360px, 100vw" width="900" height="1200" alt="David Logan, founder of Logan Marine" loading="lazy">'
                  '<div class="prose"><span class="eyebrow">Founder &middot; Design/Build Contractor</span><h2>David Logan</h2>'
                  "<p>Founded by J. David Logan, our journey began with a simple vision: merge craftsmanship with passion. Since 2013 we've built on the waters of the Cape Fear coast with a steady commitment to quality.</p>"
                  "<p>David has 25+ years in construction and oversees every Logan Marine project. Logan Marine has completed 200+ waterfront jobs, holds NC contractor license #" + LICENSE + ", and was named the 2022 SBA Subcontractor of the Year.</p>"
                  f'<div class="btn-row">{btn_book(cls="btn btn-navy")}</div></div></div>')
            + sec('<div class="prose">'
                  "<h2>Our expertise</h2><p>Backed by over 225,000 hours of combined experience, our team knows every part of construction, from the precision of custom building to the toughness marine projects demand.</p>"
                  "<h2>Our mission</h2><p>Our mission is simple: set the standard for excellence in marine and upland construction along the southeast coast. We specialize in projects that need driven pile foundations, including marinas, bridges, bulkheads, docking facilities and pedestrian crossings.</p>"
                  "<p>We do business by listening first and offering practical, value-focused solutions built around what our clients need. By meeting and exceeding their expectations, we aim to earn referrals. We invest in top-tier people, modern equipment and premium materials, so we can deliver high-quality work efficiently and on schedule.</p>"
                  "<p>At Logan Marine, punctuality, professionalism and a relentless pursuit of excellence are part of everything we do.</p>"
                  "</div>", cls="sand")
            + sec(head2("Our values", "What we stand for") + '<div class="defs">'
                  '<div class="def"><h3>People and safety</h3><p>People come first. We put the safety and well-being of our team and our clients above everything else, and every project gets the care and attention to detail it needs.</p></div>'
                  '<div class="def"><h3>Integrity and excellence</h3><p>From how we talk with clients to how we build, we aim for honesty, transparency and excellence in every part of our business.</p></div>'
                  '<div class="def"><h3>Innovation and adaptability</h3><p>Our industry keeps changing. We use the latest techniques and equipment to deliver solutions that exceed our clients\' expectations.</p></div>'
                  '<div class="def"><h3>Our promise</h3><p>When you choose Logan Marine, you\'re choosing a partner dedicated to bringing your vision to life, with a commitment to quality, craftsmanship and customer satisfaction.</p></div>'
                  "</div>"
                  '<div class="prose"><h2>Join us</h2><p>Whether you\'re dreaming of a waterfront retreat or planning a large commercial project, let Logan Marine be your trusted partner every step of the way.</p></div>')
            + sec(head2("A few of our projects", "Our work") + '<div class="cards c3">'
                  + "".join(f'<a class="card" href="@/{p}">{img(f, n + " by Logan Marine", sizes="(min-width:900px) 33vw, 50vw", prefer=480)}<div class="cb"><h3>{n}</h3></div></a>'
                            for p, n, f in [("docking-facilities/", "Docks &amp; gazebos", "docking135.webp"), ("marinas/", "Salters Haven Marina", "Marys-Favorites-20-web-or-mls-Salters-Haven-Marina-9-1.webp"), ("boardwalks/", "Shallotte River Walk", "Shallotte-riverwalk-scaled.webp")])
                  + "</div>", cls="sand")
            + cta_band())
    page("about-us/", "Logan Marine | Best Marine Contractor Wilmington NC",
         "Experienced marine construction company in Wilmington, NC specializing in docks, marinas, bulkheads, and bridges - built with quality, safety, and professionalism.",
         body, schema=[{"@type": "AboutPage", "url": SITE + "/about-us/"}, {"@type": "Person", "name": "David Logan", "jobTitle": "Founder, Design/Build Contractor", "worksFor": {"@id": SITE + "/#business"}}],
         og_image="DSC_1006-scaled.webp", crumbs=[("", "About Us")])


def testimonials():
    body = (hero("Testimonials", f"What homeowners and general contractors say about working with Logan Marine. {GOOGLE_RATING} stars on Google.", "docking123.webp",
                 eyebrow="References", size="sm", crumbs=[("", "Testimonials")], ctas="book")
            + sec(quotes(["hadel", "brian", "mcferrin", "paluso"]), cls="sand")
            + sec('<div class="prose center" style="margin:0 auto"><h2>Want to talk to a past customer?</h2><p>Ask during your Waterfront Consultation. You can also tour finished Logan Marine docks near our Wilmington office.</p></div>')
            + cta_band())
    rev = [{"@type": "Review", "author": {"@type": "Person", "name": n}, "reviewBody": " ".join(ps), "itemReviewed": {"@id": SITE + "/#business"}} for n, _w, ps in TESTIMONIALS.values()]
    page("testimonials/", "Customer Testimonials | Logan Marine Wilmington NC Marine Construction",
         "Read testimonials from Logan Marine customers in Wilmington, NC. Marine construction with a focus on pile driving, floating docks, piers, boat lifts and gazebos. Call 910.319.7690.",
         body, schema=rev, og_image="docking123.webp", crumbs=[("", "Testimonials")])


def how_to_find():
    qs = [("Company reputation and business practices", ["Are you currently licensed as a general contractor in the state of North Carolina?",
           "Can you provide proof that you carry General Liability, Jones Act and USL&amp;H government-mandated Workers Comp insurance?",
           "Do you maintain business accounts with local suppliers, and are those accounts in good standing?", "How many client references will you be providing?"]),
          ("Materials and installation methods", ["What method do you use to install pilings?", "How do you protect pilings against worm infestation?",
           "What type of wood preservatives should be used for marine construction projects?", "What type of fasteners do you normally use for framing and decking connections?"]),
          ("Experience, service and follow-through", ["Will you provide a detailed written bid with a price guarantee before starting?",
           "Do you use employees or subcontractors for your installations? (People who work by the hour should have taxes deducted from every paycheck. If not, they are considered subcontractors.)",
           "Will you provide approximate start and completion dates for my project?", "Can you provide written proof or examples for all of your answers?"])]
    qhtml = '<div class="defs">' + "".join(f'<div class="def"><h3>{t}</h3><ol>' + "".join(f"<li>{q}</li>" for q in l) + "</ol></div>" for t, l in qs) + "</div>"
    body = (hero("How to Find the Top Marine Construction Company in NC", "Marine projects designed and built to last. How to find, evaluate and hire a professional marine construction contractor.",
                 "1-web-or-mls-Salters-Haven-Marina-8.webp", eyebrow="Buyer's guide", size="sm", crumbs=[("", "How to Hire")], ctas="book")
            + sec('<div class="split"><div class="prose"><h2>What is the single most important part of any marine structure?</h2>'
                  "<p>Like a house, the structural integrity of any marine structure relies on a strong foundation.</p>"
                  "<p>When you hire Logan Marine, your foundation piles are <strong>hammer driven</strong> with up to 10,000 ft/lbs of energy in every blow, the most supportive and best held-down installation available. And <strong>we protect your timber piles against worm infestation.</strong></p>"
                  "<p>Those two methods alone deal with two leading causes of marine structure failure: 1) loose foundation piles and 2) worm-infested foundation piles.</p>"
                  "<p>It all begins and ends at the foundation. But that's probably not enough to earn your full buy-in, so here are a few more things to consider before hiring a marine contractor.</p></div>"
                  '<div class="media">' + img("2517729063800904454_14087712284.webp", "Pile driving by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>")
            + sec(head2("12 questions to ask to avoid missed deadlines, surprise price increases and sloppy finish work", "The checklist") + qhtml
                  + '<div class="prose" style="margin-top:26px"><p>Once you ask these questions and review the answers, the quality contractors will stand out.</p>'
                  "<p>When we meet with you, we'll gladly give you our answers to these questions along with a complete copy of our Buyer's Checklist, including a sample of the detail that comes with every proposal.</p>"
                  "<p>Our clients know that hiring us takes the risk out of the hiring decision.</p></div>", cls="sand")
            + sec('<div class="prose"><h2>We know what it takes to earn your trust</h2>'
                  "<p>We know what it takes to earn your trust, deliver the results you expect and remove the headaches and frustrations people often have with marine construction projects.</p>"
                  f'<p>Logan Marine provides marine construction with a focus on pile driving, bulkheads, floating docks, piers, gazebos and boat lifts. Our main goal is to design and build structurally sound marine projects that look good and stand up to the severe weather so common in southeastern North Carolina.</p>'
                  f"<p>If your bulkhead, floating dock, pier, gazebo or boat lift has taken a beating and needs to be replaced, call us at {tel()} or book a Waterfront Consultation. We appreciate the opportunity to earn your business.</p>"
                  + "</div>")
            + cta_band())
    page("how-to-find/", "Find A Qualified Marine Construction | Logan Marine NC",
         "If you live or own vacation property in North Carolina and are looking for the best marine contractor call Logan Marine 910.319.7690 for all marine services",
         body, og_image="1-web-or-mls-Salters-Haven-Marina-8.webp", crumbs=[("", "How to Hire")])


# FAQ: the 10 original answers (kept) + new buyer questions (marked for David's review in REVIEW.md)
FAQ_ITEMS = [
    ("## Planning your dock or pier", ""),
    ("Do I need a CAMA permit for a dock, pier or boat lift?", "<p>In most cases, yes. New docks, piers, lifts and bulkheads on the North Carolina coast generally need a permit under the Coastal Area Management Act (CAMA) from the NC Division of Coastal Management, and some projects also need the U.S. Army Corps of Engineers. Minor repairs that don't change the footprint are often exempt. Logan Marine handles the permitting as part of your project, and David draws your layout to CAMA rules from the start so it doesn't have to be redrawn.</p>"),
    ("How long does it take to get a new dock built?", "<p>Plan on a couple of months or more from signing to the start of construction. The CAMA permit alone usually takes about a month, and materials and the build schedule take the rest. Spring and summer fill up early, so the earlier you start, the more choice you have on timing.</p><p>Once we're on site, the build itself goes fast. Pile driving for a typical residential job takes a few days, a simple pier can be done in about a week, and bigger docks with gazebos, roofs and lifts take longer. You'll get a realistic timeline at your Waterfront Consultation.</p>"),
    ("How long does my pier need to be?", "<p>Long enough to reach water deep enough for your boat at low tide, and no longer than the rules for your waterbody allow. CAMA limits how far a structure can reach into the water, and the right length depends on your shoreline, the marsh you have to cross and the depth at the end. David works this out on your actual lot during the Waterfront Consultation, using county GIS maps and aerial photos.</p>"),
    ("What drives the cost of a dock?", "<p>Every lot is different, so we don't publish prices. The biggest factors are:</p><ul>"
     "<li><strong>Pier length.</strong> The walk out to the water is where most of the money is.</li>"
     "<li><strong>Platform layout and size</strong> at the end of the pier.</li>"
     "<li><strong>Options:</strong> a gazebo or roof, boat lift, floating dock, railings, benches and bar tops.</li>"
     "<li><strong>Power and water</strong> run out to the dock, which depend on your property.</li>"
     "<li><strong>Materials</strong>, such as a timber pier versus a precast concrete pier.</li>"
     "<li><strong>Site conditions:</strong> water depth, bottom, current, exposure and access for our barge.</li></ul>"
     f'<p>For a ballpark, use <a href="@/{PRICE_PATH}">Get My Price</a> and we\'ll email it to you. For a real number, book a Waterfront Consultation.</p>'),
    ("Why don't you list prices on the website?", f'<p>Because two docks that look alike can cost very different amounts depending on the lot. The pier length, the water depth and what you add on change the number a lot. <a href="@/{PRICE_PATH}">Get My Price</a> sends you a ballpark by email based on the layout, pier length and options you pick, and the Waterfront Consultation gets you a real number for your property.</p>'),
    ("Should I build a fixed pier or a floating dock?", f'<p>A fixed dock works well in stable water. Where water levels swing with tides and storm surge, a floating dock stays usable at every tide and can often be disconnected ahead of a major storm. Many properties use both: a fixed pier out to a floating dock. See <a href="@/{W}floating-docks/">floating docks</a> and <a href="@/{W}piers-gazebos/">piers and gazebos</a>, and we\'ll recommend what fits your shoreline.</p>'),
    ("What happens at a Waterfront Consultation?", "<p>Most consultations are at our Wilmington office, and we can meet at your property when that makes more sense. You'll usually tour a few finished Logan Marine docks a few minutes from the office, then sit down with David to look at your lot on the big screen using county GIS and aerials. If you don't have a design yet, David lays one out with you as a scaled drawing that follows CAMA rules. You'll see our structural drawings, portfolio and equipment, and you'll leave with a real number for your project.</p>"),
    ("Do you build for commercial clients and communities?", f'<p>Yes. We specialize in projects that need driven pile foundations, including <a href="@/marinas/">marinas</a>, <a href="@/bridges/">bridges</a>, <a href="@/bulkheads/">bulkheads</a>, <a href="@/docking-facilities/">docking facilities</a> and pedestrian crossings. Our work includes Salters Haven Marina, the Shallotte River Walk and marina work at Camp Lejeune. Logan Marine was named the 2022 SBA Subcontractor of the Year.</p>'),
    ("## How we build", ""),
    ("What method do you use to install pilings?", "<p>We use a marine pile driving barge, built from steel and engineered specifically for driving deep foundation piles. Piles are driven with 10,000 ft/lbs of impact in every blow. Engineered pile bearing capacities can be provided on request using blow count data. Driven piles offer the highest hold-down capacity, which matters when flood waters rise and storm surges roll in, because your wooden pier will float if it isn't properly secured. Driven piles also offer the highest support capacity, which matters because pilings sink when substantial weight is added, such as boat lifts and gazebos. We also offer an HDPE jacket that protects the piling against worm infestation. Without this protection, your pilings will rot and need to be replaced. Many companies in the Wilmington area use water jetting to install pilings. Through experience, we know those installations don't hold up as well to heavy loads and severe storms as driven pilings.</p>"),
    ("What type of wood do you recommend for use in marine construction?", "<p>Every piece of lumber is pressure treated to meet AWPA specifications for salt water splash zones. AWPA (American Wood Protection Association) standards are recognized and used worldwide for marine projects, and the AWPA has been writing lumber specifications since 1904. Above Ground treatment lumber is not suitable for marine construction. It simply won't give you the long-lasting durability you expect. It may be fine for a deck, but not for docks.</p>"),
    ("What supports and fasteners should I consider for my dock?", "<p>We use bolts and stainless steel screws because they extend the service life of your dock. Nails rust, and when they do, the structural integrity of your dock suffers. Nails are cheaper to install, but they won't give you the long-lasting strength of bolts and stainless steel screws. We also use 4x4 torsion beams, 4x4 stringers and 4x6 flotation supports, bolted to laminated double 2x10 bands, for the structural integrity of our docks.</p>"),
    ("How do you protect my dock from worm infestation?", "<p>Every piling we install comes standard with PVC piling wraps that keep out wood-eating pests. We include this in our price because without it, your pilings will deteriorate where it counts most: just above the ocean floor, where these creatures thrive. The worst part is that your pilings rot beneath you and you have no way of knowing until it's too late. Your pilings are the foundation of your pier and dock, and we protect them the same way you protect your home against termites. Another benefit of the PVC wraps: barnacles and oysters won't grow on them either, so your pilings look good for years.</p>"),
    ("## Working with Logan Marine", ""),
    ("How will you update me on the progress of my project?", "<p>Our detailed planning process, pre-construction checklist, written installation process and daily supervision by David Logan all keep your project on time. Keeping you informed lets you see that progress is being made, especially when some phases, like demolition, go much faster than others, like railing installation. If you're traveling, we can email you photos so you stay up to date.</p>"),
    ("Do you use employees or subcontractors on your marine projects?", "<p>We only use in-house employees for the structural parts of your project. Marine construction takes skills honed through constant learning about new materials, installation methods and processes. Those best practices have to be taught, practiced and learned by a professional crew before they're applied to your project. Using part-time workers or subcontractors makes quality almost impossible to maintain, since those workers don't get continual training. Contractors who use them may offer a lower price, but the customer usually ends up with lower quality.</p>"),
    ("Who will be supervising my project on a day-to-day basis?", "<p>David Logan has direct oversight of all our projects. He has over 45,000 hours of experience and has supervised the completion of over 750 construction projects since 2001. That keeps every part of your project following our written installation process and any other requirements for your job.</p>"),
    ("What business insurance do you maintain?", "<p>We maintain $1 million of liability insurance and the government-mandated workers compensation insurance. We also carry USL&amp;H and Jones Act coverage, and we'll give you our insurance agent's contact information so you can verify it. Many contractors advertise that they're \u201cfully insured,\u201d which doesn't tell you much. In North Carolina, a contractor with employees is required to carry workers compensation insurance. If a worker is injured on your property and the contractor doesn't have the right insurance, you could be liable for injuries and rehabilitation, and your homeowner's or business insurance may or may not cover it. It's smart to check with your insurance carrier that the contractor's coverage is adequate and that all crew members are covered.</p>"),
    ("Can you explain your warranty?", "<p>We provide a 1-year warranty on labor and installation for all marine construction projects. If your installation fails in the first year under normal wear and tear because of our workmanship, we'll fix it at no cost to you. Our clients know that hiring us takes the risk out of the hiring decision.</p>"),
    ("What is your service area?", f'<p>We\'re based in <a href="@/{W}">Wilmington, NC</a> and serve the whole region, including Atlantic Beach, <a href="@/carolina-beach/">Carolina Beach</a>, <a href="@/hampstead-nc/">Hampstead</a>, Jacksonville, <a href="@/leland-nc/">Leland</a>, Little River, <a href="@/oak-island-nc/">Oak Island</a>, Ocean Isle Beach, <a href="@/sneads-ferry-nc/">Sneads Ferry</a>, Swansboro, <a href="@/topsail-beach/">Topsail Beach</a>, <a href="@/wrightsville-beach/">Wrightsville Beach</a> and <a href="@/southport/">Southport</a>.</p>'),
    ("Are you licensed?", f"<p>Yes. Logan Marine holds North Carolina contractor license #{LICENSE}.</p>"),
]


def faq():
    body = (hero("Frequently Asked Questions About Marine Construction", "Permits, timelines, materials, pier length and what drives the cost, answered plainly.",
                 "DSC_1386-scaled.webp", eyebrow="FAQ", size="sm", crumbs=[("", "FAQ")])
            + sec('<div class="prose"><p class="lead">Logan Marine provides marine construction with a focus on pile driving, floating docks, piers, boat lifts and gazebos. Our goal is to design and build structurally sound marine projects that look good and stand up to the severe weather so common in southeastern North Carolina.</p>'
                  f"<p>Don't see your question? Call or text {tel()}.</p></div>" + faq_block(FAQ_ITEMS), cls="sand")
            + cta_band())
    page("faq/", "Marine Construction FAQs | Marine Contractor Wilmington NC",
         "Frequently asked questions about marine construction projects by Logan Marine in Wilmington NC: CAMA permits, timelines, pier length, materials and cost drivers.",
         body, schema=[faq_schema(FAQ_ITEMS)], og_image="DSC_1386-scaled.webp", crumbs=[("", "FAQ")])


def consult():
    body = (hero("Schedule a Waterfront Consultation", "See docks we've built, lay out yours on your own lot, and leave with a real number.", "DSC_1451-scaled.webp",
                 eyebrow="Schedule Consultation", size="sm", crumbs=[("", "Waterfront Consultation")], ctas="book")
            + sec('<div class="split" style="align-items:start"><div class="prose">'
                  "<h2>What to expect</h2>"
                  "<p>Most Waterfront Consultations happen at our Wilmington office. We can also meet at your property when that makes more sense. Plan on about an hour. Here's how it usually goes:</p>"
                  "<ol><li><strong>See finished work.</strong> Ride a few minutes from the office to tour docks we've built.</li>"
                  "<li><strong>Look at your lot.</strong> Your property on the big screen with county GIS and aerials.</li>"
                  "<li><strong>Lay out your dock.</strong> Already have a design? Bring it. If not, David draws one with you to scale, following CAMA rules.</li>"
                  "<li><strong>Get a real number.</strong> You'll see our drawings, portfolio and equipment, and leave with pricing for your project.</li></ol>"
                  f'<div class="btn-row">{btn_book(cls="btn btn-price")}{tel("Call " + PHONE, cls="btn btn-line", icon=True)}</div>'
                  f'<h3 style="margin-top:34px">Logan Marine</h3><address class="nap" style="font-style:normal">{esc(STREET)}<br>{CITY}, {REGION} {ZIP}<br>Call or text {tel()}<br>Email <a href="mailto:{EMAIL}">{EMAIL}</a></address>'
                  "</div>" + lead_form(title="Prefer we call you?", sub="Send your details and David or the office will call to set a time.") + "</div>", cls="sand")
            + sec(head2("Just want a ballpark first?", "Get My Price") + price_callout("Get a ballpark by email", "Pick a layout and pier length and add your options. No prices are shown on the site; your ballpark comes by email."), cls="white"))
    page("schedule-consultation/", "Schedule a Consultation | Logan Marine Construction",
         "Contact Logan Marine to schedule a consultation for custom marine construction projects, including docks, marinas, bulkheads, & boat lifts in Wilmington, NC.",
         body, schema=[{"@type": "ContactPage", "url": SITE + "/schedule-consultation/"}], og_image="DSC_1451-scaled.webp", crumbs=[("", "Waterfront Consultation")])


def careers():
    body = (hero("Career Opportunities", "Logan Marine is a growing marine construction company in Wilmington, NC.", "docking52.webp",
                 eyebrow="Careers", size="xs", crumbs=[("", "Careers")], ctas=None, note=False)
            + sec('<div class="job prose" style="max-width:860px"><span class="eyebrow">Logan Marine &middot; Wilmington, NC</span><h2>Accounting &amp; Operations Manager</h2>'
                  "<p>Logan Marine is a growing marine construction company. We are seeking a highly organized, detail-oriented <strong>Accounting &amp; Operations Manager</strong> to take ownership of our financial systems and support day-to-day business operations.</p>"
                  "<p>This is a key role, working directly with ownership to maintain accurate financials, ensure compliance and support continued growth.</p>"
                  "<h3>Key responsibilities</h3><ul><li>Manage full-cycle accounting (AP, AR, payroll, reconciliations, financial reporting)</li><li>Maintain accurate, GAAP-compliant financial records</li><li>Oversee job costing and WIP accounting across all projects</li><li>Produce monthly financial statements and weekly reporting</li><li>Coordinate with CPA on tax filings and year-end close</li><li>Support purchasing, invoicing and cost control</li><li>Assist with permitting, insurance and general business operations</li></ul>"
                  "<h3>What we're looking for</h3><ul><li>Strong accounting background with hands-on experience</li><li>Experience with job costing (construction experience preferred)</li><li>Highly organized and detail-oriented</li><li>Able to work independently and manage multiple responsibilities</li><li>Comfortable in a small business environment with a wide range of duties</li></ul>"
                  "<h3>Why this role</h3><ul><li>High level of responsibility and ownership</li><li>Direct collaboration with the business owner</li><li>Opportunity to grow into a senior leadership role (CFO track)</li><li>Stable, growing company with long-term potential</li></ul>"
                  "<h3>How to apply</h3><p>We use a short questionnaire to understand candidates beyond a resume. To be considered, please complete our 10 to 15 minute questionnaire.</p>"
                  f'<a class="btn btn-navy" href="{CAREERS_FORM}" target="_blank" rel="noopener">Open the questionnaire</a></div>', cls="sand"))
    page("career-opportunities/", "Career Opportunities - Logan Marine Wilmington", "View current career opportunities for Logan Marine, Wilmington NC.",
         body, schema=[{"@type": "JobPosting", "title": "Accounting & Operations Manager", "description": "Manage full-cycle accounting, job costing and WIP, monthly financials and support day-to-day operations for a growing marine construction company in Wilmington, NC.",
                        "hiringOrganization": {"@id": SITE + "/#business"}, "employmentType": "FULL_TIME", "datePosted": "2026-12-18",
                        "jobLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "addressLocality": CITY, "addressRegion": REGION, "postalCode": ZIP, "addressCountry": "US", "streetAddress": STREET}}}],
         og_image="docking52.webp", crumbs=[("", "Careers")])


def privacy():
    body = (hero("Privacy Policy", "", None, eyebrow="Logan Marine", size="xs", crumbs=[("", "Privacy Policy")], ctas=None, note=False)
            + sec('<div class="prose policy">'
                  "<p>Logan Marine (\u201cwe,\u201d \u201cour,\u201d or \u201cus\u201d) respects your privacy and is committed to protecting any personal information you share with us. This Privacy Policy explains how we collect, use and protect your information when you visit our website.</p>"
                  "<h2>1. Information we collect</h2><p>We may collect certain information from you when you:</p><ul><li>Fill out a contact form, request a consultation or request a price.</li><li>Subscribe to our newsletter or updates.</li><li>Browse our website (information such as your IP address, browser type and general site usage may be collected automatically).</li></ul>"
                  "<h2>2. How we use your information</h2><p>We use this information to:</p><ul><li>Respond to your inquiries or service requests.</li><li>Provide quotes and project information.</li><li>Improve our website and customer experience.</li><li>Communicate updates, news or promotions (only if you have opted in).</li></ul>"
                  "<h2>3. Text messages</h2><p>If you give us your mobile number, we may text you about your inquiry and your project. Message and data rates may apply. Reply STOP to opt out at any time, or HELP for help. We do not sell or share your mobile number or text messaging consent with third parties for their marketing.</p>"
                  "<h2>4. Data protection</h2><p>We take reasonable measures to safeguard your information against loss, theft and unauthorized access.</p>"
                  "<h2>5. Sharing of information</h2><p>We do not sell or rent personal information. We may share limited data with trusted service providers who help us operate our business or website, provided they agree to keep it confidential.</p>"
                  "<h2>6. Your rights</h2><p>You can contact us at any time if you would like to:</p><ul><li>Update or correct your contact details.</li><li>Ask to be removed from our records or mailing lists.</li><li>Learn more about how we handle your information.</li></ul>"
                  "<h2>7. Links to other websites</h2><p>Our website may contain links to third-party websites. We are not responsible for the privacy practices or content of those sites.</p>"
                  f"<h2>8. Contact us</h2><p>If you have any questions about this Privacy Policy or how we handle your data, contact us at {tel()} or <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</p>"
                  "</div>", cls="white"))
    page("privacy-policy/", "Privacy Policy | Logan Marine NC", "How Logan Marine collects, uses and protects the information you share through loganmarine.com.",
         body, crumbs=[("", "Privacy Policy")])


VIDEOS = [("boardwalk-edited", "video-capture-2992.webp", "Boardwalk"), ("demo-hurricane-damaged-pier", "video-capture-8865.webp", "Demolishing a storm-damaged pier"),
          ("900-ft-pier", "video-capture-8194.webp", "900-foot pier"), ("docking-facility", "video-capture-280.webp", "Docking facility"),
          ("gazebo", "video-capture-3685.webp", "Gazebo"), ("hog-slat-pier", "video-capture-553.webp", "Pier along a rock shoreline"),
          ("joel-video", "video-capture-5361.webp", "Bulkhead from the water"), ("gazebo-bartops-and-benches", "video-capture-9192.webp", "Gazebo bar tops and benches"),
          ("let-the-water-in", "video-capture-9662.webp", "Let the water in"), ("precast-concrete-pier", "video-capture-7351.webp", "Precast concrete pier"),
          ("pile-driving-3", "video-capture-8632.webp", "Pile driving"), ("pile-driving-2", "video-capture-8059.webp", "Pile driving from the barge"),
          ("pile-driving-1", "video-capture-3148.webp", "Pile driving in the marsh"), ("sheet-pile-driving-1", "video-capture-3510.webp", "Sheet pile driving"),
          ("timber-pier", "video-capture-2874.webp", "Timber pier")]


def videos():
    items = "".join(f'<figure class="vid"><video controls preload="none" playsinline poster="@/assets/img/{IMGS[p]["slug"]}-480.webp"><source src="@/assets/video/{v}.mp4" type="video/mp4"></video><figcaption>{esc(t)}</figcaption></figure>'
                    for v, p, t in VIDEOS)
    body = (hero("Videos", "Pile driving, dock construction and finished waterfront projects, straight from the job site.", "DSC_1453-scaled.webp",
                 eyebrow="Logan Marine in action", size="sm", crumbs=[("", "Videos")])
            + sec(f'<div class="vids">{items}</div>', cls="sand")
            + cta_band())
    vs = [{"@type": "VideoObject", "name": t, "description": t + " by Logan Marine", "thumbnailUrl": SITE + f"/assets/img/{IMGS[p]['slug']}-480.webp",
           "contentUrl": SITE + f"/assets/video/{v}.mp4", "uploadDate": "2024-02-01"} for v, p, t in VIDEOS]
    page("videos/", "Marine Construction Project Videos | Logan Marine Wilmington NC",
         "See Logan Marine in action with videos of pile driving, dock construction, and completed waterfront projects including gazebos and boardwalks.",
         body, schema=vs, og_image="DSC_1453-scaled.webp", crumbs=[("", "Videos")])


def register():
    about(); testimonials(); how_to_find(); faq(); consult(); careers(); privacy(); videos()
