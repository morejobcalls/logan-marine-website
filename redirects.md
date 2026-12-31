# Redirects: old loganmarine.com → new site

**No ranking URL changes.** All 26 pages of the current site keep the exact same path, so no 301s are needed for v1.

| Old URL | New URL | Status |
|---|---|---|
| / | / | same |
| /services/ | /services/ | same |
| /marine-construction-company-wilmington-nc/ | same | same |
| /marine-construction-company-wilmington-nc/piers-gazebos/ | same | same |
| /marine-construction-company-wilmington-nc/floating-docks/ | same | same |
| /marine-construction-company-wilmington-nc/custom-lift-solutions/ | same | same |
| /marine-construction-company-wilmington-nc/driven-pilings/ | same | same |
| /dock-deck-repairs-southeastern-nc/ | same | same |
| /bulkheads/ | same | same |
| /docking-facilities/ | same | same |
| /marinas/ | same | same |
| /boardwalks/ | same | same |
| /bridges/ | same | same |
| /videos/ | same | same |
| /southport/ | same | same |
| /topsail-beach/ | same | same |
| /leland-nc/ | same | same |
| /carolina-beach/ | same | same |
| /wrightsville-beach/ | same | same |
| /faq/ | same | same |
| /how-to-find/ | same | same |
| /testimonials/ | same | same |
| /about-us/ | same | same |
| /schedule-consultation/ | same | same |
| /career-opportunities/ | /about-us/ | 301 (David 12/23: careers page retired; the repo holds a forwarding stub) |
| /privacy-policy/ | same | same |
| /page-sitemap.xml (Yoast) | /page-sitemap.xml | kept (same list as /sitemap.xml) |
| /sitemap_index.xml (Yoast) | /sitemap_index.xml | kept, points to /sitemap.xml |

## New URLs (nothing to redirect)
- /hampstead-nc/, /oak-island-nc/, /sneads-ferry-nc/ (new town pages)
- /instant-quote/ (price tool, built separately)

## Not carried over (WordPress internals, no ranking value)
`/wp-content/uploads/...` image and video files, `/feed/`, `/wp-json/`, `/xmlrpc.php`, `/?s=` search. These will 404 after the switch. The photos and the 15 project videos now live under `/assets/img/` and `/assets/video/`.

GitHub Pages adds the trailing slash itself (`/faq` → `/faq/`). If a URL ever changes later, add a 301 (GitHub Pages can't send server 301s; move hosting to Cloudflare Pages with a `_redirects` file, or use a per-path redirect page with `<link rel="canonical">` + meta refresh as a stopgap).
