# Go-live checklist: loganmarine.com

Target publish Jan 1, 2027. Must publish by Jan 8, 2027 (agreement Exhibit A, Section 4). Nothing below happens until David approves the site.

## 0. Before the switch
1. **David's written approval** of the preview (and of the review list in the client folder (`REVIEW - new site for David - 2026-12-18.md`)).
2. **Rankings baseline recorded** (agreement Exhibit A §2b): Search Console export (queries + pages, last 3 months) or a Semrush position snapshot for loganmarine.com. Save it in the client folder `15 - Website Rebuild 2026-12/`.
3. **Old site archived** (already have `snapshot-2026-12-18/`; also ask the web guy for a full WordPress backup). The old host stays up for 30 days as the fallback.
4. **Price tool** at `/instant-quote/` is live and approved (owned by the price-tool build; it has its own noindex flag, flip it too).
5. **Forms**: `LEAD_ENDPOINT` in `assets/site.js` points at the Worker. Send one test lead marked `TEST - delete` from the live preview and confirm it lands in GHL with source fields. Do not test against the live intake more than once.
6. **Phone**: if the tracked website line is ready, set `TRACKED_PHONE` in `assets/site.js` (digits only). The schema keeps the main office number on purpose.
7. **Analytics**: `GTM_ID` in `_src/build.py` is the container on the current site (`GTM-5CPKHP8`, likely set up by the old web vendor). Confirm who owns it and that we have access, or swap in a container we control. It only renders when `PREVIEW = False`.

## 1. Flip the site from preview to live (repo)
```bash
cd ~/code/logan-marine-website
# in _src/build.py set:  PREVIEW = False
python3 _src/build.py        # rewrites every page: robots meta -> index,follow; robots.txt -> Allow + Sitemap; adds GTM
python3 _src/check.py        # must print 0 problems
echo "loganmarine.com" > CNAME
git add -A -- . ':!instant-quote' ':!assets/price-tool'   # price tool files are committed by their owner
git commit -m "Go live: indexable, GTM, custom domain"
git push
```
Then GitHub → repo **Settings → Pages → Custom domain** = `loganmarine.com` (should read the CNAME file). Leave "Enforce HTTPS" until the certificate is issued.

## 2. DNS at GoDaddy (client provides the 2FA code)
Current records are in `15 - Website Rebuild 2026-12/dns-snapshot-2026-12-18.txt`. Change ONLY these:

| Record | Now | Change to |
|---|---|---|
| `A @` | `162.241.242.50` (old host) | **four** A records: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` |
| `AAAA @` | none | **four** AAAA records: `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153` |
| `CNAME www` | `loganmarine.com` | `morejobcalls.github.io` |

**Do NOT touch:** `MX` (Microsoft 365), the root `TXT` records (SPF `v=spf1 include:spf.protection.outlook.com -all`, `ms=...`, `MS=...` verification), `autodiscover`, `_dmarc`, `selector1/selector2._domainkey`, `enterpriseregistration`, `lyncdiscover`, `sip`, or anything under `lc.loganmarine.com` (GHL email sending). `docks.loganmarines.com` is a different domain and is not involved.

Screenshot the GoDaddy DNS page before and after.

## 3. After DNS propagates (minutes to a few hours)
1. GitHub Pages shows the domain as verified and the certificate issued → tick **Enforce HTTPS**.
2. Every old URL returns 200 on the new site:
   ```bash
   while read u; do printf "%s " "$u"; curl -s -o /dev/null -w "%{http_code}\n" -L "$u"; done < "/Volumes/T7/SPG/3. FULFILLMENT/Clients/Logan Marine/15 - Website Rebuild 2026-12/urls.txt"
   ```
3. `https://loganmarine.com/robots.txt` shows `Allow: /` and the sitemap line. View source on a page: `<meta name="robots" content="index, follow...">`.
4. Email still works: `dig +short MX loganmarine.com` = `0 loganmarine-com.mail.protection.outlook.com.` Send a test to and from info@loganmarine.com.
5. Submit `https://loganmarine.com/sitemap.xml` in Google Search Console and request indexing for the home page and the Wilmington page.
6. Watch rankings for 60 days (agreement §2b). Compare to the baseline weekly.

## Roll back (if anything is wrong)
In GoDaddy: delete the 4 GitHub A and 4 AAAA records, restore `A @ 162.241.242.50`, set `www` CNAME back to `loganmarine.com`. The old WordPress site is untouched on its host for 30 days.


## Price tool page
- `instant-quote/index.html` is hand-built (not made by `_src/build.py`): delete its `<meta name="robots" content="noindex, nofollow">` line at go-live.
- Before go-live: publish GHL #010/#011 + activate triggers, swap the E1 video link (see `14 - Instant Price Tool 2026-12/ghl/`).
