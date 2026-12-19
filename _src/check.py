"""Integrity check: every internal href/src/srcset/poster resolves to a file; no other-client names; no prices."""
import os, re, sys, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SKIP_DIRS = {".git", "_src", "instant-quote", "assets"}
bad = []; pages = 0
BANNED = re.compile(r"biviano|oasis|\bMPC\b|mr\.? patio|E&amp;C|E&C|roof giants|decksperts|morejobcalls|more job calls|hurricane[- ]proof|free estimate|\bestimate\b|lorem", re.I)
PRICE = re.compile(r"\$\s?\d")
for dp, dns, fns in os.walk(ROOT):
    dns[:] = [d for d in dns if d not in SKIP_DIRS and not d.startswith(".")]
    for fn in fns:
        if not fn.endswith(".html"): continue
        f = os.path.join(dp, fn); pages += 1
        s = open(f, encoding="utf-8").read()
        rel = os.path.relpath(f, ROOT)
        s_ns = re.sub(r"<script.*?</script>", "", s, flags=re.S)
        refs = re.findall(r'(?:href|src|poster)="([^"]+)"', s_ns)
        for ss in re.findall(r'srcset="([^"]+)"', s):
            refs += [x.strip().split(" ")[0] for x in ss.split(",")]
        for r in refs:
            r = html.unescape(r)
            if re.match(r"^(https?:|tel:|sms:|mailto:|#|data:)", r): continue
            target = r.split("#")[0].split("?")[0]
            if fn == "404.html":
                path = os.path.join(ROOT, target)
            else:
                path = os.path.normpath(os.path.join(dp, target))
            if "instant-quote" in path: continue
            if path.endswith("/") or os.path.isdir(path): path = os.path.join(path, "index.html")
            if not os.path.exists(path): bad.append((rel, r))
        text = re.sub(r"<script.*?</script>", "", s, flags=re.S)
        for m in BANNED.finditer(text): bad.append((rel, "BANNED: " + m.group(0)))
        for m in PRICE.finditer(re.sub(r"<[^>]+>", " ", text).replace("$1 million of liability", "")): bad.append((rel, "PRICE: " + m.group(0)))
        if s.count("<h1") != 1: bad.append((rel, f"h1 count {s.count('<h1')}"))
for b in bad: print(b)
print(f"{pages} html files checked, {len(bad)} problems")
sys.exit(1 if bad else 0)
