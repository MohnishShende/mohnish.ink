#!/usr/bin/env python3
"""
Fail-closed Production Release & Checksum Gate for mohnish.ink.
Validates the built `dist/` directory against `publication_manifest.json` before
GitHub Pages artifact upload. Zero external Python dependencies (stdlib only).
"""
import os, re, sys, json, hashlib, xml.etree.ElementTree as ET
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
MANIFEST = json.loads((ROOT / "publication_manifest.json").read_text(encoding="utf-8"))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


class PageInspector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.srcs = []
        self.inline_styles = 0
        self.h1_count = 0
        self.robots = ""
        self.canonical = ""
        self.og_image = ""
        self.tables = 0
        self.maths = 0

    def handle_starttag(self, tag, attrs):
        ad = dict(attrs)
        if ad.get("id"):
            self.ids.add(ad["id"])
        if "style" in ad:
            self.inline_styles += 1
        if tag == "h1":
            self.h1_count += 1
        elif tag == "table":
            self.tables += 1
        elif tag == "math":
            self.maths += 1
        elif tag == "a" and ad.get("href"):
            self.links.append(ad["href"])
        elif tag == "link":
            rel = (ad.get("rel") or "").lower()
            href = ad.get("href") or ""
            if rel == "canonical":
                self.canonical = href
            elif rel in ("stylesheet", "icon", "alternate") and href.startswith("/"):
                self.srcs.append(href)
        elif tag in ("img", "script") and ad.get("src", "").startswith("/"):
            self.srcs.append(ad["src"])
        elif tag == "meta":
            name = (ad.get("name") or "").lower()
            prop = (ad.get("property") or "").lower()
            if name == "robots":
                self.robots = ad.get("content", "")
            elif prop == "og:image":
                self.og_image = ad.get("content", "")


def resolve_local_path(href: str) -> Path | None:
    path_only = href.split("#", 1)[0].split("?", 1)[0]
    if not path_only.startswith("/"):
        return None
    cand = DIST / path_only.lstrip("/")
    if cand.is_file():
        return cand
    if cand.is_dir() and (cand / "index.html").is_file():
        return cand / "index.html"
    return None


def main():
    errors = []
    checks = {}

    if not DIST.is_dir():
        raise SystemExit("dist/ directory not found; run `npm run build` first.")

    # 1. Explicit publication allowlist match (exact 53 works in src/content/works and dist/)
    expected_slugs = {w["slug"] for w in MANIFEST["public_works"]}
    actual_slugs = {p.stem for p in (ROOT / "src/content/works").glob("*.md")}
    if expected_slugs != actual_slugs:
        errors.append(f"Allowlist mismatch! extra={actual_slugs - expected_slugs}, missing={expected_slugs - actual_slugs}")
    for w in MANIFEST["public_works"]:
        target = resolve_local_path(w["route"])
        if target is None:
            errors.append(f"Missing built HTML for approved work route: {w['route']}")
    checks["approved_works"] = len(expected_slugs)

    # 2. Exact immutable approved PDFs & zero unapproved PDFs (incl. Junko Ogata HTML-only)
    expected_pdfs = {p["filename"]: p["sha256"] for p in MANIFEST["approved_pdfs"]}
    dist_pdfs = sorted(DIST.rglob("*.pdf"))
    checks["approved_pdfs"] = len(dist_pdfs)
    if len(dist_pdfs) != len(expected_pdfs):
        errors.append(f"PDF count mismatch: dist has {len(dist_pdfs)}, manifest allows {len(expected_pdfs)}")
    for dp in dist_pdfs:
        if dp.name not in expected_pdfs:
            errors.append(f"Unapproved PDF present in dist: {dp.relative_to(DIST)}")
        elif sha256_file(dp) != expected_pdfs[dp.name]:
            errors.append(f"PDF SHA-256 checksum mismatch: {dp.name}")
    if any("junko" in p.name.lower() or "ogata" in p.name.lower() for p in dist_pdfs):
        errors.append("Junko Ogata PDF unexpectedly present (HTML-only rule violated)!")

    # 3. Official mohnish.ink brand assets (zero imohnish-*)
    brand_dir = DIST / "assets/brand"
    for rb in (
        "mohnish-header-light.png", "mohnish-header-dark.png",
        "mohnish-favicon.svg", "mohnish-favicon-16.png", "mohnish-favicon-32.png", "mohnish-favicon-48.png",
        "mohnish-social-1200x630.png",
    ):
        if not (brand_dir / rb).is_file():
            errors.append(f"Missing brand asset: {rb}")
    imohnish_files = [p.name for p in DIST.rglob("*imohnish*")]
    if imohnish_files:
        errors.append(f"Unexpected iMohnish assets in dist: {imohnish_files}")

    # 4. CNAME, .nojekyll, robots.txt, sitemap.xml, publications.xml
    if (DIST / "CNAME").read_text(encoding="utf-8").strip() != "mohnish.ink":
        errors.append("dist/CNAME mismatch")
    if not (DIST / ".nojekyll").exists():
        errors.append("dist/.nojekyll missing")
    if "Sitemap: https://mohnish.ink/sitemap.xml" not in (DIST / "robots.txt").read_text(encoding="utf-8"):
        errors.append("dist/robots.txt missing Sitemap directive")

    sm_root = ET.fromstring((DIST / "sitemap.xml").read_text(encoding="utf-8"))
    sm_urls = [el.text for el in sm_root.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
    checks["sitemap_urls"] = len(sm_urls)
    if len(sm_urls) != len(expected_slugs) + 10:
        errors.append(f"Expected {len(expected_slugs) + 10} sitemap URLs, got {len(sm_urls)}")

    rss_root = ET.fromstring((DIST / "publications.xml").read_text(encoding="utf-8"))
    rss_items = rss_root.findall(".//item")
    checks["rss_items"] = len(rss_items)
    if len(rss_items) != len(expected_slugs):
        errors.append(f"Expected {len(expected_slugs)} RSS items, got {len(rss_items)}")

    # 5. Exclusion, Privacy, Local-Path & QA-Wording Leak Scan across ALL dist/ files
    forbidden_tokens = [
        "somerton-man-analytical-addendum", "agent mohnish",
        "@gmail.com",
        "from-attraction-to-action", "mayankcharisma",
        "empathic-duality", "nar-upf", "/cv/", "/volumes/", "/users/",
    ]
    # Confidential exclusion terms are matched by SHA-256 so the names never appear
    # in this public repository. Word-prefix hashes: {prefix length: {sha256}}.
    hashed_word_prefixes = {
        6: {"77e204e9f3f5add5cb90b6c4d51c659cf179365fb34bb1d2d418b14b5ccfb63c"},
        12: {"694a7d8aed912c996657de4c5037d3305ec5f48a8def01da132a8416e176fe21"},
    }
    hashed_bigrams = {"7e0c30422498564e255bfac926d10bcd033cdc294917c7e54ed4b80a9eaed9c1"}

    def _h(s: str) -> str:
        return hashlib.sha256(s.encode("utf-8")).hexdigest()

    def hashed_hits(txt: str) -> int:
        words = re.findall(r"[a-z0-9]+", txt)
        hits = 0
        for w in set(words):
            for n, digests in hashed_word_prefixes.items():
                if len(w) >= n and _h(w[:n]) in digests:
                    hits += 1
        for pair in {f"{a} {b}" for a, b in zip(words, words[1:])}:
            if _h(pair) in hashed_bigrams:
                hits += 1
        return hits
    forbidden_qa = [
        "private local preview", "private preview", "source-reconciled",
        "astro + zod", "live approved baseline", "edition & verification notice",
        "migration-note", "pending release approval",
    ]
    leaks = []
    for f in sorted(DIST.rglob("*")):
        if not f.is_file():
            continue
        if f.suffix.lower() in (".html", ".xml", ".txt", ".json", ".pf_meta", ".pf_fragment", ".pf_index"):
            txt_low = f.read_bytes().decode("utf-8", errors="ignore").lower()
            for tok in forbidden_tokens:
                if tok in txt_low:
                    leaks.append((str(f.relative_to(DIST)), tok))
            if hashed_hits(txt_low):
                leaks.append((str(f.relative_to(DIST)), "confidential-term (hashed)"))
            if f.suffix.lower() == ".html":
                for qa in forbidden_qa:
                    if qa in txt_low:
                        leaks.append((str(f.relative_to(DIST)), f"QA:{qa}"))
    checks["exclusion_and_qa_leaks"] = len(leaks)
    if leaks:
        errors.append(f"Found {len(leaks)} leaks: {leaks[:10]}")

    # 6. Full HTML integrity: links, anchors, assets, inline styles, H1, robots, canonical, OG image
    html_files = sorted(DIST.rglob("*.html"))
    checks["html_pages"] = len(html_files)
    page_ids = {}
    parsed = {}
    broken_links, broken_anchors, broken_assets = [], [], []

    for hf in html_files:
        rel = "/" + str(hf.relative_to(DIST))
        route = rel[:-len("index.html")] if rel.endswith("index.html") else rel
        pi = PageInspector()
        pi.feed(hf.read_text(encoding="utf-8"))
        parsed[route] = pi
        page_ids[hf] = pi.ids

        if pi.inline_styles > 0:
            errors.append(f"Inline style CSP violation on {route}: {pi.inline_styles}")

        is_stub = route in ("/404.html", "/essays/no-exemption/")
        if not is_stub:
            if pi.h1_count != 1:
                errors.append(f"Expected 1 <h1> on {route}, got {pi.h1_count}")
            if pi.robots != "index, follow":
                errors.append(f"Expected robots=index, follow on {route}, got {pi.robots!r}")
            if pi.og_image != "https://mohnish.ink/assets/brand/mohnish-social-1200x630.png":
                errors.append(f"Unexpected og:image on {route}: {pi.og_image!r}")
            if pi.canonical != f"https://mohnish.ink{route}":
                errors.append(f"Canonical mismatch on {route}: {pi.canonical!r}")
        elif "noindex" not in pi.robots:
            errors.append(f"Expected noindex on stub {route}, got {pi.robots!r}")

    for hf in html_files:
        rel = "/" + str(hf.relative_to(DIST))
        route = rel[:-len("index.html")] if rel.endswith("index.html") else rel
        pi = parsed[route]
        for src in pi.srcs:
            if resolve_local_path(src) is None:
                broken_assets.append((route, src))
        for href in pi.links:
            if href.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            if href.startswith("#"):
                frag = href[1:]
                if frag and frag not in page_ids[hf]:
                    broken_anchors.append((route, href))
            elif href.startswith("/"):
                target = resolve_local_path(href)
                if target is None:
                    broken_links.append((route, href))
                elif "#" in href:
                    frag = href.split("#", 1)[1]
                    if frag and target in page_ids and frag not in page_ids[target]:
                        broken_anchors.append((route, href))

    checks["broken_links"] = len(broken_links)
    checks["broken_anchors"] = len(broken_anchors)
    checks["broken_assets"] = len(broken_assets)
    if broken_links: errors.append(f"Broken links: {broken_links[:8]}")
    if broken_anchors: errors.append(f"Broken anchors: {broken_anchors[:8]}")
    if broken_assets: errors.append(f"Broken assets: {broken_assets[:8]}")

    # 7. Landmark & Semantic Citation Regressions
    om_html = (DIST / "books/the-operating-manual/index.html").read_text(encoding="utf-8")
    for p_txt in (
        "Principle 3 — Psychological States Can Shift Perception and Judgment",
        "Principle 4 — Temporary States Should Not Produce Permanent Decisions",
        "Principle 5 — Curiosity Is Usually More Useful Than Certainty",
        "Part V — Decision Making and Living Deliberately",
    ):
        if not re.search(rf"<h[23][^>]*>{re.escape(p_txt)}</h[23]>", om_html):
            errors.append(f"Operating Manual missing heading: {p_txt}")
    if "<li>“This changes everything.”</li>\n</ul>\n<p>I will pause before acting.</p>" not in om_html:
        errors.append("Operating Manual #how-to-use-this-manual list-to-paragraph boundary failed!")
    if om_html.count('class="om-checkbox"') != 216:
        errors.append("Operating Manual checkbox count != 216")
    if "Then go and live the life" not in om_html:
        errors.append("Operating Manual Final Page missing")

    ic_html = (DIST / "publications/inescapable-chain/index.html").read_text(encoding="utf-8")
    if "5.2 The Pleistocene Overkill Hypothesis and Megafaunal Extinctions</h3>" not in ic_html:
        errors.append("Inescapable Chain 5.2 heading missing")
    ic_notes_map = {int(m.group(1)): m.group(2) for m in re.finditer(r'<p id="note-(\d+)"[^>]*>(.*?)</p>', ic_html, re.S)}
    ic_refs = list(re.finditer(r'(.{0,70})<sup id="fnref-(\d+)"><a href="#note-(\d+)"[^>]*>\[(\d+)\]</a></sup>', ic_html, re.S))
    IC_EXPECTED_34 = [
        ("1", "noble savage", "Discourse on Inequality"),
        ("2", "blunt force trauma", "Lahr, M. M. et al."),
        ("3", "base of their economy", "Kramer, S. N."),
        ("4", "kidnapping women", "Chagnon, N. A."),
        ("5", "overhunting", "Martin, P. S."),
        ("6", "authoritarian rule", "Doyle, W."),
        ("7", "later Stalin", "Pipes, R."),
        ("8", "systemic inequalities", "Wood, G. S."),
        ("9", "will of the people", "Gilens, M. and Page, B. I."),
        ("10", "political dissent", "Brady, A. M."),
        ("11", "regulate populations", "Zuboff, S."),
        ("12", "persecuted", "McManners, J."),
        ("13", "punishable by death", "Cook, M."),
        ("14", "systemic oppression", "Olivelle, P."),
        ("15", "victims’ suffering", "Doyle, T. P."),
        ("16", "extreme violence", "Breslaw, E. G."),
        ("17", "political power", "Kamen, H."),
        ("18", "Ephesians 5:22", "The Holy Bible"),
        ("19", "male guardianship", "Ahmed, L."),
        ("20", "widowhood", "The Laws of Manu"),
        ("21", "early Church", "Pagels, E."),
        ("22", "subcontinent", "Lal, V."),
        ("23", "historical accuracy", "The Koran"),
        ("24", "direct violence", "Shipman, P."),
        ("25", "human colonization", "Martin, P. S."),
        ("26", "proceed with caution", "Metz, C."),
        ("27", "human survival", "Musk, E."),
        ("32", "technocratic agendas", "Schur, N."),
        ("33", "blamed and targeted", "Chancel, L. and Piketty, T."),
        ("34", "destroyer of worlds", "Bird, K. and Sherwin, M. J."),
        ("35", "uncontrollable and dangerous", "Metz, C."),
        ("36", "never mourned or even counted", "Douglas, J. E. and Olshaker, M."),
        ("37", "without support", "Seymour, M."),
        ("38", "publication of the work", "Knoepflmacher, U. C."),
    ]
    if len(ic_refs) != 34 or len(ic_notes_map) != 34:
        errors.append(f"Inescapable Chain expected 34/34 notes, got {len(ic_refs)}/{len(ic_notes_map)}")
    else:
        for idx_c, (m_c, (e_num, e_ctx, e_cite)) in enumerate(zip(ic_refs, IC_EXPECTED_34), 1):
            ctx_plain = re.sub(r"<[^>]+>", "", m_c.group(1))
            r_id, n_id, disp = int(m_c.group(2)), int(m_c.group(3)), m_c.group(4)
            ntxt = ic_notes_map.get(n_id, "")
            if disp != e_num or r_id != n_id or f'href="#fnref-{r_id}"' not in ntxt or e_ctx not in ctx_plain or e_cite not in ntxt:
                errors.append(f"Inescapable Chain semantic mismatch #{idx_c}: expected {e_cite!r}")
        if "<em>The Endurance of Frankenstein</em>, 1979." not in ic_notes_map.get(34, ""):
            errors.append("Inescapable Chain Note 38 missing complete title/year")
    checks["inescapable_chain_semantic_citations"] = f"{len(ic_refs)}/{len(ic_notes_map)} verified bidirectional"

    sm_html = (DIST / "investigative-research/somerton-man/index.html").read_text(encoding="utf-8")
    if parsed["/investigative-research/somerton-man/"].tables != 51:
        errors.append("Somerton Man expected 51 tables")
    if "<td>Two combs or metal comb body property.</td><td>Fragmentary</td>" not in re.sub(r"\s+<", "<", sm_html):
        errors.append("Somerton Man PE-0012 Custody column check failed")
    if parsed["/publications/nested-presence/"].maths != 14:
        errors.append("Nested Presence expected 14 MathML elements")
    if parsed["/publications/selective-usb-supply-chain-compromise/"].tables != 3 or parsed["/publications/selective-usb-supply-chain-compromise/"].maths < 40:
        errors.append("Selective USB tables/MathML check failed")
    if parsed["/monographs/francisco-macias-nguema/"].tables != 13:
        errors.append("FMN expected 13 tables")

    # Compute deterministic SHA-256 tree digest of dist/
    h_all = hashlib.sha256()
    fcount = 0
    for f in sorted(DIST.rglob("*")):
        if f.is_file():
            h_all.update(str(f.relative_to(DIST)).encode("utf-8"))
            h_all.update(sha256_file(f).encode("utf-8"))
            fcount += 1
    checks["dist_files"] = fcount
    checks["dist_sha256_tree_digest"] = h_all.hexdigest()

    report = {"status": "PASS" if not errors else "FAIL", "checks": checks, "errors": errors}
    print(json.dumps(report, indent=2))
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
