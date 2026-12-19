"""Page registry. Content comes from the 2026-12-18 snapshot of loganmarine.com and
client-confirmed facts (CLIENT-CONTEXT.md). Nothing here is invented: no prices, no new
project claims. Pages marked new=True are additions for David's review."""
from build import *  # noqa
import p_services, p_towns, p_misc


def register():
    p_misc.home()
    p_services.register()
    p_towns.register()
    p_misc.register()


def not_found_body():
    return (hero("We couldn't find that page", "It may have moved when the site was rebuilt. Everything is still here.", "docking123.webp",
                 eyebrow="404", size="sm", ctas="price")
            + sec(head2("Where to next?") + chips([("", "Home"), ("services/", "Services"), ("docking-facilities/", "Project gallery"),
                                                  ("faq/", "FAQ"), ("schedule-consultation/", "Waterfront Consultation")]))
            + cta_band())
