"""Town pages. The six existing town pages keep their snapshot copy (cleaned).
Hampstead, Oak Island and Sneads Ferry are NEW (listed as service areas on the old FAQ page)
and stick to facts that are true of every Logan Marine job: no local project claims."""
from build import *  # noqa

W = "marine-construction-company-wilmington-nc/"
STD_LINKS = [(W + "floating-docks/", "Floating dock construction and repair"), (W + "driven-pilings/", "Driven piling installation"),
             (W + "piers-gazebos/", "Dock, pier and gazebo building"), (W + "custom-lift-solutions/", "Boat lifts, jet ski lifts and commercial lifts"),
             ("bulkheads/", "Bulkheads, boardwalks and seawalls"), ("dock-deck-repairs-southeastern-nc/", "Storm damage repair and structural restoration")]


def link_list(items=STD_LINKS):
    return '<ul class="checks">' + "".join(f'<li><a href="@/{p}">{esc(n)}</a></li>' for p, n in items) + "</ul>"


def town_page(path, town, title, desc, h1, sub, hero_img, blocks, faq=None, quote_keys=("hadel",), new=False, og=None):
    body = (hero(h1, sub, hero_img, eyebrow=f"Marine Construction &middot; {town}, NC", crumbs=[("", town)])
            + trust() + "".join(blocks)
            + sec(head2("Services for " + town + " waterfront owners", "What we build") + service_cards(SERVICES[:8]), cls="sand")
            + (sec(head2(f"{town} marine construction FAQ", "Questions") + faq_block(faq)) if faq else "")
            + sec(head2("What customers say", "Reviews") + quotes(list(quote_keys), short=True), cls="sand" if not faq else "white")
            + sec(head2("Other areas we serve", "Service area") + area_chips(path), cls="white" if not faq else "sand")
            + cta_band(f"Book a Waterfront Consultation for your {town} property"))
    schema = [service_schema("Marine Construction", path, desc, town)]
    if faq:
        schema.append(faq_schema(faq))
    page(path, title, desc, body, schema=schema, og_image=og or hero_img, crumbs=[("", town)], new=new)


def P(*paras):
    return "".join(f"<p>{x}</p>" for x in paras)


def southport():
    town_page("southport/", "Southport", "Marine Construction Southport NC | Marine Repairs Service NC",
              "If you live or own vacation property in Southport, NC and need driven pilings or a new dock, pier or boat lift, call Logan Marine 910.319.7690",
              "Marine Contractor in Southport, NC", "Coastal structures built to last, for Southport homes and Brunswick County vacation property.", "docking88-scaled.webp", [
        sec('<div class="split"><div class="prose"><h2>Do the job right the first time</h2>' + P(
            "If you live in Southport or own vacation property in Brunswick County and need a marine construction project designed to withstand the elements, Logan Marine is here to help. We specialize in driven pilings, floating docks, piers, boat lifts and gazebos tailored to your shoreline and engineered for strength.",
            "We didn't set out to become the biggest marine contractor in the Wilmington area. We built our business on a single principle: do the job right the first time. That's why Southport homeowners turn to Logan Marine when they want lasting, low-maintenance waterfront structures that perform year after year.")
            + '</div><div class="media">' + img("Kayak-Launch-1.webp", "Pier and gazebo with kayak launch built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>"),
        sec('<div class="prose"><h2>Marine construction services in Southport, NC</h2>' + P(
            "Our team builds for homeowners along the Cape Fear River, Dutchman Creek and the Intracoastal Waterway. Whether you need a new installation or a full replacement after storm damage, we use proven methods and commercial-grade materials.")
            + link_list()
            + P("Unlike many older docks in Southport that use \u201cwashed-in\u201d pilings, we drive all pilings with 10,000 ft/lbs of impact using our custom-engineered steel barge. That gives maximum hold-down and support capacity, especially in flood-prone areas and salt water. Every piling includes a PVC jacket to protect against wood-boring organisms.")
            + "<h2>Built with commercial-grade materials</h2><p>Every Logan Marine structure is built for durability in Southport's saltwater splash zones:</p>"
            + checks(["AWPA-rated pressure-treated lumber", "316 stainless steel screws, no nails", "4x4 torsion beams and 4x6 flotation supports", "Laminated double 2x10 banding with bolted joints", "Paraffin wax-treated decking to resist water intrusion and warping"])
            + P("Our floating docks are engineered to commercial standards and adapted for residential or marina use in and around Southport. Engineered specifications are available on request.")
            + price_callout() + "</div>", cls="white"),
        sec(head2("Why Southport homeowners choose Logan Marine", "Why Logan") + '<div class="defs">'
            '<div class="def"><h3>Experienced oversight</h3><p>Every project is directly supervised by David Logan.</p></div>'
            '<div class="def"><h3>In-house installation crews</h3><p>We never outsource critical structural work. Our trained team follows our written installation process from start to finish.</p></div>'
            '<div class="def"><h3>Consistent communication</h3><p>Whether you\'re local or managing a vacation home, we provide updates throughout the build.</p></div>'
            '<div class="def"><h3>Designed to last</h3><p>We understand the local tides, wind and permitting requirements, and we build with them in mind.</p></div></div>'
            + '<div class="prose">' + P("If you've had to rebuild your dock, pier or lift multiple times, it might be time for a better solution. Our systems are built for the long haul, not just the next storm season.")
            + "<h2>Serving Southport and coastal Brunswick County</h2>" + P(
                "Logan Marine serves waterfront homeowners throughout Southport and the surrounding area, including homes near the Southport Marina, Bay Street and the Cape Fear River. We know the local terrain, weather and building code requirements that matter most to your project.",
                f'Searching for a marine construction company near you in Southport, NC? See the <a href="@/docking-facilities/">project gallery</a>, then let\'s talk about your project. Whether you need a brand-new build or help replacing an aging structure, we\'re ready to earn your trust through quality work and clear communication.') + "</div>"),
    ], quote_keys=("brian",))


def topsail():
    town_page("topsail-beach/", "Topsail Beach", "Dock Building & Marine Construction Topsail Beach, NC | Logan Marine",
              "If you live or own vacation property in Topsail, NC and need driven pilings or a new dock, pier or boat lift, call Logan Marine 910.319.7690",
              "Marine Contractor in Topsail Beach, NC", "Built for coastal durability: docks, piers, gazebos and lifts for Topsail Beach and coastal Pender County.", "docking17.webp", [
        sec('<div class="split"><div class="prose"><h2>Built for coastal durability</h2>' + P(
            "Homeowners in Topsail Beach who need marine construction built to last call Logan Marine. We specialize in custom marine construction for coastal North Carolina properties, from driven pilings and floating docks to piers, gazebos and boat lifts.",
            "Logan Marine serves Topsail Beach and nearby towns with marine projects designed to stand up to storms, tides and long-term coastal exposure. If your dock, pier or lift has been rebuilt too many times, it might be time for a better builder's approach.")
            + '</div><div class="media">' + img("02_Bald-Eagle-scaled.webp", "Gazebo pier built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>"),
        sec('<div class="prose"><h2>Marine construction services in Topsail Beach, NC</h2>' + P(
            "Our team builds durable, site-specific marine systems using proven installation methods and materials rated for saltwater splash zones. We serve full-time residents and vacation homeowners alike.")
            + link_list()
            + P("Many older docks in Topsail Beach were built using \u201cwashed-in\u201d pilings. While faster and cheaper, that method doesn't provide the long-term strength this high-exposure coastal environment needs. We only use driven pilings, and we drive them deep with 10,000 ft/lbs of impact using our steel marine barge. Blow count data and pile capacity documentation are available on request.")
            + "<h2>Built to withstand tides, floods and salt air</h2><p>Every piling is installed with a protective PVC jacket to defend against wood-boring organisms and rot. Our methods are designed for maximum structural support, using:</p>"
            + checks(["AWPA-rated pressure-treated lumber", "Bolted 2x10 laminated banding, no nails", "Stainless steel fasteners and 4x4 torsion beams", "Paraffin wax-treated decking with kerfed undersides"])
            + P("Every detail, from splash zone treatment to joint strength, is chosen to extend the life of your dock or lift in Topsail Beach's demanding marine climate.") + price_callout() + "</div>", cls="white"),
        sec(head2("Why Topsail Beach clients trust Logan Marine", "Why Logan") + '<div class="defs">'
            '<div class="def"><h3>Direct supervision by David Logan</h3><p>David oversees quality from start to finish.</p></div>'
            '<div class="def"><h3>In-house marine crews only</h3><p>No subcontractors for structural work. Every team member is trained in our build process.</p></div>'
            '<div class="def"><h3>Clear communication and updates</h3><p>Especially helpful for second-home owners who want to know what\'s happening while they\'re away.</p></div>'
            '<div class="def"><h3>Planned from day one</h3><p>We follow a detailed checklist and installation guide to keep your project on time and on budget.</p></div></div>'
            + '<div class="prose"><h2>Serving Topsail Beach and coastal Pender County</h2>' + P(
                "From waterfront homes on the Intracoastal Waterway to lots near Lea-Hutaff Island, we work throughout Topsail Beach and neighboring communities. Whether you're a full-time resident or managing a vacation property, Logan Marine is a marine contractor near you trusted across southeastern North Carolina.",
                "If your dock, boat lift or pier in Topsail Beach has seen better days, let us show you how we build smarter, safer and stronger.") + "</div>"),
    ], quote_keys=("hadel",))


def carolina():
    town_page("carolina-beach/", "Carolina Beach", "Marine Construction Carolina Beach | Marine Contractors NC",
              "If you live or own vacation property in Carolina Beach, NC and need driven pilings or a new dock, pier or boat lift, call Logan Marine 910.319.7690",
              "Marine Contractor in Carolina Beach, NC", "Built for coastal conditions: docks, piers, lifts, gazebos and bulkheads for Pleasure Island.", "Iris-Way-1-scaled.webp", [
        sec('<div class="split"><div class="prose"><h2>Built for the salt, storms and tides</h2>' + P(
            "Searching for a trusted marine contractor near you in Carolina Beach, NC? Logan Marine builds docks, piers, boat lifts, gazebos and driven pilings for homes and vacation properties along the coast, made to withstand the salt, storms and tides of southeastern North Carolina.",
            "If your structure has taken a beating, you shouldn't have to rebuild every time the weather turns.",
            "Carolina Beach sits at the southern tip of Pleasure Island, where the Cape Fear River meets the Atlantic through Carolina Beach Inlet. The waterfront runs from the ICW corridor along Snow's Cut to the canal communities on Canal Drive and the tidal marshes off Myrtle Grove Sound. Structures here deal with big tidal swings, inlet-driven current and direct storm exposure, which call for driven pilings and saltwater-rated materials throughout.")
            + '</div><div class="media">' + img("Iris-Way-2-scaled.webp", "Pier with gazebos built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>"),
        sec('<div class="prose"><h2>Full-service marine construction in Carolina Beach</h2>' + P(
            "From tidal creeks and canals to beachfront lots, we build custom marine systems using high-performance materials and proven installation methods, with attention to detail and strict quality control on every site.")
            + link_list()
            + P("We use a marine pile driving barge that delivers 10,000 ft/lbs of impact per blow, so driven pilings reach maximum hold-down and support capacity. Each piling is jacketed in protective PVC to resist marine borers and last longer.")
            + "<h2>Floating docks and structural strength</h2><p>Logan Marine builds and repairs floating docks using heavy, saltwater-rated timbers and stainless steel fasteners. Each dock is built with:</p>"
            + checks(["AWPA-treated lumber for saltwater splash zones", "4x4 torsion beams and float supports", "Bolted 2x10 laminated bands. We don't use nails", "Decking with paraffin wax treatment and kerfed undersides"])
            + P("This method helps protect against cupping, warping, checking and splintering. Our floating docks are built for commercial-grade conditions and shaped to your home or rental property's layout.")
            + "<h2>Bulkhead and seawall construction in Carolina Beach</h2>" + P(
                'Shoreline erosion is a serious issue on the ICW-facing and canal-front properties throughout Carolina Beach and Kure Beach. If your bank is slipping or your bulkhead is cracking, leaning or letting material wash through, it needs attention before it undermines the structure above it. Logan Marine installs vinyl sheet pile, concrete and timber bulkheads rated for the tidal and storm conditions along this stretch of coast. See our <a href="@/bulkheads/">bulkhead and seawall services</a>.')
            + price_callout() + "</div>", cls="white"),
        sec('<div class="prose"><h2>Why Carolina Beach homeowners choose Logan Marine</h2>' + P(
            "David Logan has direct oversight on every project, with no subcontractors for structural work, no exceptions. His crew has been building on this coast since 2013 and has handled everything from routine dock replacements to restoration after major storms. If you're a seasonal resident managing a property from out of town, we send photo updates throughout the build. Blow count and bearing capacity data is available on request for any piling installation.")
            + "<h2>Storm damage? We've got you covered</h2>" + P("Carolina Beach weather can shift fast. We repair storm-damaged docks, piers and lifts, finding the structural issues and using durable marine-rated components that help prevent future failures. We regularly repair:")
            + checks(["Rotting or loose decking", "Uplifted docks or piers", "Damaged pilings and support beams", "Boat lifts and jet ski lifts"])
            + "<h2>Serving Carolina Beach and nearby communities</h2>" + P(
                "We serve all neighborhoods in and around Carolina Beach, from Wilmington Beach and Kure Beach to homes along the Intracoastal Waterway, and we build to local permitting requirements, tidal conditions and what you want from your waterfront.",
                "Looking for a dock builder, lift installer or help with a storm-damaged pier in Carolina Beach? Logan Marine is ready to help.") + "</div>"),
    ], quote_keys=("brian",))


WB_FAQ = [
    ("Do I need a CAMA permit for a dock in Wrightsville Beach?", "<p>Yes, in most cases. Wrightsville Beach falls within the NC Coastal Area Management Act jurisdiction. New dock construction, piling replacement and any expansion of an existing footprint typically require a CAMA permit from the NC Division of Coastal Management. Minor repairs that don't change the footprint are often exempt. Logan Marine manages the permitting process as part of every project.</p>"),
    ("How do I know if my bulkhead needs repair or full replacement?", "<p>Signs that repair may be enough: minor surface cracking, isolated corrosion on tie rods, small gaps in the sheeting. Signs that replacement is likely needed: visible lean or bow in the wall, material washing through the sheeting, settlement behind the wall, or a structure that's already been patched multiple times. We assess above and below the waterline before making a recommendation.</p>"),
    ("Can you work on channel-facing properties with strong current?", "<p>Yes. Our marine pile driving barge is built for exactly these conditions. We work on Banks Channel and sound-facing properties regularly and factor current, water depth and bottom composition into the foundation design for every job.</p>"),
    ("Do you work on rental properties and vacation homes?", "<p>Yes, and we do it regularly in Wrightsville Beach. We coordinate around rental calendars, send photo updates to out-of-town owners and document all work completed. If you're managing a property remotely, we make that straightforward.</p>"),
]


def wrightsville():
    town_page("wrightsville-beach/", "Wrightsville Beach", "Marine Dock Repairs Wrightsville NC | Marine Construction NC",
              "If you live or own vacation property in Wrightsville, NC and need driven pilings or a new dock, pier or boat lift, call Logan Marine 910.319.7690",
              "Marine Contractor in Wrightsville Beach, NC", "Coastal structures built to last, engineered for Banks Channel, Masonboro Sound and Harbor Island conditions.", "Gazebo.webp", [
        sec('<div class="split"><div class="prose"><h2>Every Wrightsville lot is different</h2>' + P(
            "Wrightsville Beach sits between the Atlantic Ocean and Banks Channel, with soundside properties along Masonboro Sound and canal communities running through Harbor Island and Causeway Drive. Some properties face open-water exposure on the channel, others sit on tidal creeks and protected coves, and the construction requirements are different at every site. Logan Marine has worked throughout Wrightsville Beach on both soundside and channel-facing properties, and we engineer every structure for the conditions at that location, not a generic coastal standard.",
            "We serve homeowners and vacation property owners throughout Wrightsville Beach with floating docks, driven pilings, boat lifts, piers, gazebos, bulkheads and storm repairs.")
            + '</div><div class="media">' + img("DSC_1454-scaled.webp", "Lit pier and gazebo built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>"),
        sec('<div class="prose"><h2>What makes Wrightsville Beach waterfront construction different</h2>' + P(
            "Banks Channel carries real current and fetch, enough that an undersized or poorly anchored dock will show it within a season. Soundside properties on Masonboro Sound deal with sustained wind and the kind of chop that fixed docks handle poorly if the pilings aren't driven to depth. The canal communities on Harbor Island are more sheltered, but the soft bottom common there means piling depth and spacing matter more than they appear to on the surface.",
            "Erosion is an active problem on the sound-facing lots. Bulkhead failures along Banks Channel and Masonboro Sound tend to speed up once they start, and a failing wall that gets through one storm season often doesn't survive the next. We assess the full waterfront when we're on a job, not just the specific thing the homeowner called about.")
            + "<h2>Marine construction services in Wrightsville Beach, NC</h2>"
            + f'<h3>Dock building</h3><p>Fixed pier and floating dock construction for soundside, channel-facing and canal properties. We use our marine pile driving barge to drive pilings to the correct depth for your site, engineered to hold down in flood conditions, not just support the surface load. Learn more about our <a href="@/docking-facilities/">dock construction</a>.</p>'
            + f'<h3>Bulkhead and seawall construction</h3><p>We install vinyl sheet pile, concrete and timber bulkheads rated for channel-exposed and tidal conditions. If your bank is moving, it needs to be addressed before it becomes a foundation problem for everything above it. See our <a href="@/bulkheads/">bulkhead and seawall services</a>.</p>'
            + f'<h3>Boat lift installation and service</h3><p>Logan Marine is a Golden Boat Lift dealer. We install and service the full lineup, from jet ski lifts and pontoon lifts to larger yacht systems, integrated with <a href="@/{W}floating-docks/">floating docks</a> when needed.</p>'
            + f'<h3>Floating docks</h3><p>For tidal and channel-exposed properties where fixed dock access is limited by changing water levels, designed and anchored for the current and storm exposure at your site. Learn more about <a href="@/{W}floating-docks/">floating dock installation</a>.</p>'
            + f'<h3>Driven pilings</h3><p>We drive pilings with 10,000 ft/lbs of impact using our custom-engineered steel marine barge, and all pilings include protective PVC jackets against marine borers. See our <a href="@/{W}driven-pilings/">driven piling services</a>.</p>'
            + f'<h3>Dock and deck repair</h3><p>Storm damage, piling failure, rotted deck boards. We assess above and below the waterline before recommending a scope of work. See <a href="@/dock-deck-repairs-southeastern-nc/">dock and deck repair</a>.</p>'
            + price_callout() + "</div>", cls="white"),
        sec('<div class="prose"><h2>What we\'ve seen in Wrightsville Beach</h2>' + P(
            "Channel-facing properties in Wrightsville Beach take a harder beating than most homeowners expect. Boat wakes from Banks Channel traffic, combined with tidal current and storm surge, put constant sideways stress on pilings and substructure. We regularly get called to look at docks built with washed-in pilings, jetted into position rather than driven, that have started to shift after a few years. The fix always costs more than the right foundation would have. Every Logan Marine structure starts with driven pilings, regardless of site or size.")
            + "<h2>Why Wrightsville Beach homeowners call Logan Marine</h2>" + P(
                "David Logan has direct oversight on every project, with no subcontractors for structural work, no exceptions. His crew has been building on this coast since 2013, including on Banks Channel and the Wrightsville Beach sound. If you're a seasonal resident or managing a rental property, we send photo updates throughout the build. Blow count and bearing capacity data is available on request for any piling installation.") + "</div>"),
    ], faq=WB_FAQ, quote_keys=("hadel",))


def leland():
    town_page("leland-nc/", "Leland", "Marine Construction & Dock Builder in Leland, NC | Logan Marine",
              "Logan Marine builds and repairs docks, bulkheads, boat lifts, and piers for waterfront properties throughout Leland, NC and Brunswick County.",
              "Marine Construction &amp; Dock Building in Leland, NC", "Docks, lifts, piers and bulkheads on the Brunswick River, Cape Fear River and Leland's canal communities.", "DSC_1422-scaled.webp", [
        sec('<div class="prose">' + P(
            "Leland's waterfront has grown fast. Communities like Highland Shores, The Bluffs on the Cape Fear, Waterford and Compass Pointe have brought a steady stream of new docks, boat lifts and private piers to the Brunswick River, Sturgeon Creek and the canal systems that run through the area. Logan Marine builds and repairs those structures, and we're based right across the river in Wilmington, so we're on-site quickly and know this stretch of water well.")
            + "<h2>Building on Leland's waterfront: what's different here</h2>" + P(
                "Leland's waterfront isn't uniform, and the construction challenges aren't either. The Brunswick River and Cape Fear River frontage along communities like Highland Shores and The Bluffs carries real tidal movement and current. Structures here need to be anchored for it: driven pilings, not washed-in ones, and hardware rated for constant water exposure.",
                "The canal communities are a different problem. Canals in neighborhoods like Waterford and Mallory Creek are sheltered from open water, but the soft bottom and close quarters make piling depth and spacing more critical than they look. We've pulled out a lot of canal docks in Leland that were undersized for the soil conditions: pilings that looked fine from the deck but had no real bearing capacity underneath.",
                "Shoreline erosion is also common on the river-facing lots. Tides and boat wakes work on the bank constantly, and a bulkhead that was adequate ten years ago may be failing now without obvious signs above the waterline. We check the full waterfront when we're on a job, not just the structure the customer called about.") + "</div>"),
        sec(head2("Marine construction services in Leland, NC", "Services", "Whether you need a new dock built from scratch or an aging structure repaired, Logan Marine handles the full scope of waterfront construction for homes and communities throughout Leland and Brunswick County.")
            + '<div class="defs">'
            f'<div class="def"><h3>Dock building</h3><p>Fixed piers, floating docks and combination systems on the Brunswick River, Cape Fear River and Leland\'s canals. Every dock is supported by driven pilings, not washed-in, so it holds when the water comes up. See <a href="@/docking-facilities/">docking facilities and dock construction</a>.</p></div>'
            f'<div class="def"><h3>Dock and deck repair</h3><p>Storm damage, dry rot, failing pilings. We assess the full structure, above and below the waterline, before recommending a scope of work. See <a href="@/dock-deck-repairs-southeastern-nc/">dock and deck repair</a>.</p></div>'
            f'<div class="def"><h3>Bulkhead and seawall construction</h3><p>Vinyl sheet pile, concrete and timber bulkheads designed for the Brunswick River and Leland\'s tidal canals. If your bank is moving, deal with it before it becomes a foundation problem. See <a href="@/bulkheads/">bulkheads and seawalls</a>.</p></div>'
            f'<div class="def"><h3>Boat lift installation and service</h3><p>Logan Marine is a Golden Boat Lift dealer. We install and service the full lineup, from jet ski and pontoon lifts to larger yacht systems. See <a href="@/{W}custom-lift-solutions/">boat lifts</a>.</p></div>'
            f'<div class="def"><h3>Driven pilings</h3><p>Every dock, pier and lift we build starts with a proper foundation. We use a marine pile driving barge to drive pilings to the right depth for your site. See <a href="@/{W}driven-pilings/">driven pilings</a>.</p></div>'
            "</div>" + price_callout(), cls="white"),
        sec('<div class="split"><div class="prose"><h2>What we\'ve seen in Leland</h2>' + P(
            "A recent job in a Leland canal community started as a deck board replacement. Once we got below the waterline, three of the six pilings had deteriorated past the point of wrapping. They needed to be driven out and replaced entirely. The homeowner had no idea; the dock felt solid from the surface. That's the nature of saltwater construction here. What looks fine above the deck line isn't always fine below it, and a surface repair on a compromised foundation is money spent twice. We scope every job from the bottom up.")
            + "<h2>Leland waterfront communities we serve</h2>"
            + checks(["Highland Shores: Brunswick River access, community boat dock", "The Bluffs on the Cape Fear: Cape Fear River frontage", "Compass Pointe: ICWW-adjacent with canal access", "Waterford: canal-front properties throughout", "Mallory Creek: residential waterway access", "Brunswick Forest: Town Creek River Launch and surrounding waterways"])
            + P("If your community or property isn't listed, give us a call. If you're on the water in Brunswick County, we can get to you.")
            + "<h2>Why Leland homeowners call Logan Marine</h2>" + P(
                "Leland is five minutes from our base in Wilmington, which means fast response times when you need repairs after a storm. David Logan has direct oversight on every project, with no subcontractors for structural work, and we've been building on the Cape Fear coast since 2013. Every structure we build comes with a one-year labor and installation warranty.")
            + '</div><div class="media">' + img("2298346137457096668_14087712284.webp", "Dock construction by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>"),
    ], quote_keys=("hadel",))


# ------------------------------------------------------------------ NEW towns (review with David)
def _new_town(path, town, county, water, hero_img, side_img, extra_para):
    blocks = [
        sec('<div class="split"><div class="prose">'
            f"<h2>Docks, piers and lifts for {town} waterfront owners</h2>"
            + P(f"{town} is part of the {county} County coast Logan Marine serves from our base in Wilmington. {water}",
                "We build docks, piers, gazebos, boat lifts, floating docks and bulkheads, and we repair what storms and time have worn down. Every structure is planned around your shoreline and built by our own crews, with David Logan overseeing the work.",
                extra_para)
            + '</div><div class="media">' + img(side_img, "Dock built by Logan Marine", sizes="(min-width:900px) 45vw, 100vw") + "</div></div>"),
        sec('<div class="prose"><h2>How we build, wherever the water is</h2>'
            + P("The same standards go into every Logan Marine job, whether it's in Wilmington or an hour up or down the coast:")
            + checks(["Pilings hammer-driven from our steel pile driving barge, with up to 10,000 ft/lbs of energy in every blow, instead of jetted in",
                      "PVC jackets on pilings to keep out wood-boring worms",
                      "Lumber treated to AWPA standards for saltwater splash zones",
                      "Bolts and 316 stainless steel screws, no nails",
                      "In-house crews for all structural work, no subcontractors",
                      "A one-year labor and installation warranty"])
            + "<h2>Permits handled</h2>"
            + P("Most new docks, piers, lifts and bulkheads on the North Carolina coast need a CAMA permit from the NC Division of Coastal Management, and some also need the U.S. Army Corps of Engineers. Logan Marine manages the permitting as part of the job.")
            + f"<h2>Services for {town}</h2>" + link_list() + price_callout() + "</div>", cls="white"),
    ]
    return blocks


def hampstead():
    town_page("hampstead-nc/", "Hampstead", "Dock Builder & Marine Contractor in Hampstead, NC | Logan Marine",
              "Logan Marine builds docks, piers, gazebos, boat lifts and bulkheads for waterfront homes in Hampstead, NC and coastal Pender County. Call 910.319.7690.",
              "Marine Contractor in Hampstead, NC", "Docks, piers, gazebos, boat lifts and bulkheads for Hampstead and coastal Pender County.", "docking13.webp",
              _new_town("hampstead-nc/", "Hampstead", "Pender", "Waterfront here sits along the Intracoastal Waterway and Topsail Sound, with tidal creeks and marsh between the mainland and the islands.",
                        "docking13.webp", "DSC_1358-scaled.webp",
                        "Most first meetings happen at our Wilmington office, a short drive down US-17. You can see finished Logan Marine docks nearby, lay out your dock on your own lot, and leave with a real number."),
              quote_keys=("hadel",), new=True)


def oak_island():
    town_page("oak-island-nc/", "Oak Island", "Dock Builder & Marine Contractor in Oak Island, NC | Logan Marine",
              "Logan Marine builds docks, piers, boat lifts, gazebos and bulkheads for waterfront homes on Oak Island, NC and coastal Brunswick County. Call 910.319.7690.",
              "Marine Contractor in Oak Island, NC", "Docks, piers, lifts, gazebos and bulkheads for Oak Island and coastal Brunswick County.", "DSC_1386-scaled.webp",
              _new_town("oak-island-nc/", "Oak Island", "Brunswick", "Oak Island sits between the Intracoastal Waterway and the Atlantic, so soundside and canal lots deal with tides, boat wakes and storm exposure.",
                        "DSC_1386-scaled.webp", "DSC_1400-scaled.webp",
                        "Own a second home on the island? We send photo updates during the build so you can follow along from wherever you are."),
              quote_keys=("brian",), new=True)


def sneads():
    town_page("sneads-ferry-nc/", "Sneads Ferry", "Dock Builder & Marine Contractor in Sneads Ferry, NC | Logan Marine",
              "Logan Marine builds docks, piers, boat lifts, bulkheads and marina structures in Sneads Ferry, NC and coastal Onslow County. Call 910.319.7690.",
              "Marine Contractor in Sneads Ferry, NC", "Docks, piers, boat lifts and bulkheads for Sneads Ferry and coastal Onslow County.", "docking122.webp",
              _new_town("sneads-ferry-nc/", "Sneads Ferry", "Onslow", "Waterfront here runs along the New River and the Intracoastal Waterway, from protected creeks to open water.",
                        "docking122.webp", "docking88-scaled.webp",
                        "Our work in Onslow County includes marina work at Camp Lejeune, where we coordinated environmental and archaeological permits with the general contractor (read the reference on our testimonials page)."),
              quote_keys=("mcferrin",), new=True)


def register():
    wrightsville(); carolina(); leland(); southport(); topsail(); hampstead(); oak_island(); sneads()
