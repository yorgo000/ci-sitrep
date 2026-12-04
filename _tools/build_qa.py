#!/usr/bin/env python3
"""Build the QA mirror into qa/ (the single QA — Yorgo, 2026-12-04).

Strips GoatCounter, injects an in-flow QA banner + noindex, for the
levels-as-pages site: the main pages (sitrep/diff/landscape/
background/instruments) + the sub-pages + the standalone tool pages
+ the dashboard redirect, verified by verify_levels.py (the variant
verify — the single-page verify.py cannot run on a split site).

qa/index.html is a minimal meta-refresh redirect to sitrep.html
(coordinator resolution F2 — sitrep.html is the landing page). It
is written AFTER the banner post-processing, so the redirect stays
minimal.

Assumes the levels root is already built (build_html.py levels,
build_page.py for the sub-pages, build_audit.py, export_findings.py).

Usage: python3 _tools/build_qa.py   (run from the levels root)
Push:  loop github.py put over qa/ (qa/* paths only).

History: this builder was build_qa_levels.py (output qa-levels/)
until 2026-12-04, when Yorgo ruled a single QA: the old single-page
qa/ mirror and its builder were retired (2026-11-28 / 2026-12-04)
and the levels QA took the plain qa/ path.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QA = ROOT / "qa"
WATCHES_VENV = (Path.home() / "workspace" / "your_files" / "watches"
                / "_tools" / "venv" / "bin" / "python")
PY = str(WATCHES_VENV) if WATCHES_VENV.exists() else sys.executable

ROOT_EXTS = {".html", ".md", ".json", ".png", ".css", ".js"}
MIRROR_DIRS = ("archive", "data", "youtube")

GOAT_RE = re.compile(r'<script[^>]*goatcounter[^>]*></script>\n?', re.IGNORECASE)
# The QA banner sits IN FLOW at the very top of the page (static, not
# sticky): the page drops by the banner's height to accommodate it, so
# it never covers anything — it scrolls away like ordinary content.
# (Yorgo, 2026-11-25: the sticky banner hid the Tools drawer's heading
# behind it.) Fixed overlays that start at the viewport top (the Tools
# drawer; on phones the HUD slide-out sidebar) must start BELOW the
# banner while it is visible: the banner script publishes the banner's
# visible height as --qa-banner-h on <html> (its bottom edge in
# viewport coordinates, clamped at 0 once scrolled past), and
# OVERLAY_STYLE offsets those overlays by it. On prod there is no
# banner and no override style, so nothing changes. This also subsumes
# the old tracker.html special case (spec item 33): a static banner
# never paints over the tool's own sticky header.
BANNER_JS = (
    '<script>(function(){var b=document.getElementById("qa-banner");'
    'if(!b)return;var q=false;'
    'function s(){q=false;document.documentElement.style.setProperty('
    '"--qa-banner-h",Math.max(0,b.getBoundingClientRect().bottom)+"px");}'
    'function r(){if(!q){q=true;requestAnimationFrame(s);}}'
    's();window.addEventListener("scroll",r,{passive:true});'
    'window.addEventListener("resize",r);'
    'window.addEventListener("load",r);})();</script>\n'
)
BANNER = (
    '<div id="qa-banner" style="position:static;background:#b3543f;'
    'color:#fff;font:600 15px/1.4 system-ui,sans-serif;padding:8px 16px;'
    'text-align:center">QA &mdash; review copy, not the live report &middot; '
    '<a href="../index.html" style="color:#fff;text-decoration:underline">'
    'live report &rarr;</a></div>\n'
    + BANNER_JS
)
OVERLAY_STYLE = (
    '<style>/* QA banner offset: fixed overlays start below the '
    'in-flow QA banner while it is visible (--qa-banner-h, set by '
    'the banner script; 0 once scrolled past). QA-only. */\n'
    '.tools-drawer{top:var(--qa-banner-h,0px);'
    'height:calc(100vh - var(--qa-banner-h,0px));'
    'height:calc(100dvh - var(--qa-banner-h,0px))}\n'
    '@media (max-width:900px){nav.sidebar{top:var(--qa-banner-h,0px);'
    'height:calc(100vh - var(--qa-banner-h,0px));'
    'height:calc(100dvh - var(--qa-banner-h,0px))}}\n'
    '</style>\n'
)
NOINDEX = '<meta name="robots" content="noindex, nofollow">\n'
# F2: qa/index.html redirects to the landing page.
REDIRECT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="refresh" content="0; url=sitrep.html">
<title>CI SITREP — Code &amp; Finance</title>
</head>
<body>
<p><a href="sitrep.html">Continue to CI SITREP</a></p>
<script>window.location.replace("sitrep.html");</script>
</body>
</html>
"""


def run(cmd, **kw):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, **kw)
    return r


def main():
    # 1. Verify the variant build first; a failing build never reaches QA.
    v = run([PY, "_tools/verify_levels.py"])
    tail = (v.stdout + v.stderr).strip().splitlines()[-5:]
    print("\n".join(tail))
    if v.returncode != 0:
        print("verify_levels.py FAILED — QA build aborted.", file=sys.stderr)
        sys.exit(1)

    # 2. Rebuild qa/ from scratch. ("qa-levels" stays excluded so a
    # lingering pre-2026-12-04 local mirror can never ship inside qa/.)
    if QA.exists():
        shutil.rmtree(QA)
    QA.mkdir()
    n_files = 0
    for p in sorted(ROOT.iterdir()):
        if p.name in ("qa", "qa-levels", "_tools", "_review") \
                or p.name.startswith("."):
            continue
        if p.is_file() and p.suffix in ROOT_EXTS:
            shutil.copy2(p, QA / p.name)
            n_files += 1
    for d in MIRROR_DIRS:
        src = ROOT / d
        if src.is_dir():
            shutil.copytree(
                src, QA / d,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
            )
            n_files += sum(1 for _ in (QA / d).rglob("*") if _.is_file())

    # 3. Post-process QA HTML: strip analytics, add banner + noindex.
    n_html = 0
    n_stripped = 0
    for html in sorted(QA.rglob("*.html")):
        if html.name == "index.html":
            continue  # replaced by the redirect below
        text = html.read_text(encoding="utf-8")
        new, n = GOAT_RE.subn("", text)
        n_stripped += n
        if "<body" in new:
            new = re.sub(r"(<body[^>]*>)", r"\1\n" + BANNER, new, count=1)
        if "</head>" in new:
            new = new.replace("</head>", NOINDEX + OVERLAY_STYLE + "</head>", 1)
        html.write_text(new, encoding="utf-8")
        n_html += 1

    # 4. F2: the QA landing page redirects to sitrep.html.
    (QA / "index.html").write_text(REDIRECT, encoding="utf-8")
    n_html += 1

    print(f"QA mirror built: {n_files} files, {n_html} HTML pages, "
          f"GoatCounter stripped from {n_stripped} page(s).")
    print("Live at https://yorgo000.github.io/ci-sitrep/qa/ after push.")


if __name__ == "__main__":
    main()
