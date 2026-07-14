#!/usr/bin/env python3
"""
VS Design System — verification harness (Working Principle 4: verify against source).

Scans BOTH the contact sheet (HTML) AND the markdown specs (the ```css / ```html fenced
blocks) — because the markdown is what an LLM actually consumes to prototype. Static,
no-browser checks for the mistake-classes we can catch without rendering.

Per-file checks:
  - HTML well-formed (contact sheet + ```html fragments)
  - Token resolution   — every var(--x) is defined in tokens/* (shared universe) OR locally in the same file
  - Asset fidelity     — inline icon <path d> must not be a TRUNCATION of a real asset  (iconEye / iconTickets bug)
  - No raw values      — no raw #hex in component CSS (custom-prop defs + commented component-locked exceptions exempt)
  - No side-by-side     — no data-theme="dark" on a non-body element (theming = the global toggle)
  - Reuse denylist     — no bespoke class family that duplicates a base component

Cross-file (completeness — "are all parameters + usage documented?"):
  - Variant parity     — every modifier class (vs-x--mod) used in the demo must be documented in some spec
  - Spec completeness  — each components-*.md documents how to build (Reference CSS + Markup) + its variants + when to use

CANNOT check: true layout, CSS cascade/specificity outcome, rendered pixel color, or whether prose guidance is
CORRECT/sufficient. Those stay the human visual pass — a clean harness is necessary, not sufficient.

Usage:  python3 harness.py [app|web|<path>]      (default: app — contact sheet + app/ + shared/ specs)
"""
import os, re, sys, glob
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
# Layout detection — runs from the source repo (_scripts/ beside "VS Design System v1.0.1"/
# {tokens,shared,web,app}) OR from inside a flat bundle (_scripts/ at the bundle root,
# specs + token files flat, icons at assets/icons). Bundles ship this file so downstream
# agents can self-verify (Phase 2, July 2026).
_SRC_NESTED = os.path.normpath(os.path.join(HERE, "..", "VS Design System v1.0.1"))
_PARENT = os.path.normpath(os.path.join(HERE, ".."))
if os.path.isdir(_SRC_NESTED):                                   # repo layout: _scripts beside the source package
    SRC, BUNDLE_MODE = _SRC_NESTED, False
elif os.path.isdir(os.path.join(_PARENT, "tokens")):             # embedded in the combined package (nested tokens/shared/web/app)
    SRC, BUNDLE_MODE = _PARENT, False
else:                                                            # embedded in a flat platform bundle
    SRC, BUNDLE_MODE = _PARENT, True
ICONS_DIR = os.path.join(SRC, "assets", "icons") if BUNDLE_MODE else os.path.join(SRC, "shared", "assets", "icons")
TOKENS_DIR = SRC if BUNDLE_MODE else os.path.join(SRC, "tokens")
_TOKEN_FILE = re.compile(r'(?:tokens?|typography|map-colors)[^/\\]*\.(?:md|css)$')
HEX = re.compile(r'#(?:[0-9A-Fa-f]{8}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{4}|[0-9A-Fa-f]{3})\b')
DEF = re.compile(r'(--[A-Za-z0-9-]+)\s*:')
REF = re.compile(r'var\((--[A-Za-z0-9-]+)')
MODIFIER = re.compile(r'\bvs-[a-z0-9]+(?:-[a-z0-9]+)*--[a-z0-9-]+')
RUNTIME_TOKENS = {"--reveal-radius", "--reveal-x", "--reveal-y"}   # set by JS at runtime

REUSE_DENYLIST = {
    "vs-checkout-card__cvv-input": "use the Input component (.vs-input) — don't hand-roll a field",
    "vs-checkout-card__cvv-dots":  "use the Input component (.vs-input) — don't hand-roll a field",
    "vs-checkout-card__cvv-label": "use the Input component (.vs-input) — label is .vs-input__label",
}

def load(p):
    with open(p, encoding="utf-8", errors="ignore") as f:
        return f.read()

def code_of(path):
    """All checkable code: whole file for .html; concatenated ```css/```html blocks for .md."""
    src = load(path)
    if path.endswith(".html"):
        return src
    return "\n".join(re.findall(r'```(?:css|html)\n(.*?)```', src, re.S))

def css_of(path):
    """CSS only (for the raw-hex check — body inline styles / palette swatches are not CSS rules).
    HTML comments are stripped first: a literal `<style>` inside a prose comment once caused a
    false raw-hex failure (hardened July 2026, Phase 2)."""
    src = load(path)
    if path.endswith(".html"):
        src = re.sub(r'<!--.*?-->', '', src, flags=re.S)
        return "\n".join(re.findall(r'<style>(.*?)</style>', src, re.S))
    return "\n".join(re.findall(r'```css\n(.*?)```', src, re.S))

def token_universe():
    """Every token NAME that appears in tokens/* — the dictionary (tokens are defined as CSS
    `--x: v` and also listed in markdown tables, so capture all names, not just `name:`)."""
    uni = set()
    for f in glob.glob(os.path.join(TOKENS_DIR, "*")):
        if os.path.isfile(f) and (not BUNDLE_MODE or _TOKEN_FILE.search(os.path.basename(f))):
            uni |= set(re.findall(r'--[A-Za-z0-9-]+', load(f)))
    return uni

def asset_ds():
    ds = {}
    for fn in os.listdir(ICONS_DIR):
        if fn.endswith(".svg"):
            for d in re.findall(r'\bd="([^"]+)"', load(os.path.join(ICONS_DIR, fn))):
                ds.setdefault(d, fn)
    return ds

# ── per-file checks (each returns (passed, detail)) ──────────────────────────
def c_html(code):
    try:
        HTMLParser().feed(code); return True, "well-formed"
    except Exception as e:
        return False, f"parse error: {e}"

def c_tokens(code, universe):
    local = set(DEF.findall(code))
    refs = set(REF.findall(code))
    missing = sorted(r for r in refs if r not in universe and r not in local and r not in RUNTIME_TOKENS)
    return (not missing), ("all tokens resolve" if not missing else f"undefined tokens: {missing}")

def c_assets(code, assets):
    truncated, verified = [], 0
    inline = set(re.findall(r'\bd="([^"]+)"', code))
    longs = {d: fn for d, fn in assets.items() if len(d) > 40}
    for d in inline:
        if d in assets:
            verified += 1; continue
        if len(d) > 40:
            for ad, fn in longs.items():
                if ad.startswith(d) and ad != d:
                    truncated.append(fn); break
    if truncated:
        return False, f"truncated/modified assets: {sorted(set(truncated))}"
    return True, f"no truncation ({verified} paths byte-match an asset)"

def c_raw(code):
    offenders, in_comment = [], False
    for raw in code.split("\n"):
        line, had = raw, False
        if in_comment:
            if "*/" in line: line = line.split("*/", 1)[1]; in_comment = False; had = True
            else: continue
        if "/*" in line and "*/" in line and line.index("/*") < line.rindex("*/"):
            had = True; line = re.sub(r'/\*.*?\*/', ' ', line)
        if "/*" in line:
            had = True; line = line.split("/*", 1)[0]; in_comment = True
        decl = line.split("{")[-1]
        if ":" not in decl or "#" not in decl: continue
        if decl.split(":", 1)[0].strip().startswith("--"): continue   # token def
        if had: continue                                              # commented exception
        if HEX.search(decl): offenders.append(decl.strip()[:60])
    if offenders:
        return False, f"raw hex ({len(offenders)}): {offenders[:5]}"
    return True, "no raw hex (token defs + commented exceptions exempt)"

def c_side_by_side(code):
    probs = [f'data-theme on <{m.group(1)}>' for m in re.finditer(r'<([a-z][a-z0-9-]*)\b[^>]*\bdata-theme="dark"', code) if m.group(1) != "body"]
    if re.search(r'class="[^"]*\b(?:ct-darkwrap|vs-card-cols)\b', code):
        probs.append("side-by-side wrapper class")
    return (not probs), ("none" if not probs else "; ".join(probs[:5]))

def c_reuse(code):
    hits = [f"{c} ({why})" for c, why in REUSE_DENYLIST.items() if c in code]
    return (not hits), ("no bespoke duplicates" if not hits else "; ".join(hits))

def scan_file(path, assets, universe):
    code = code_of(path)
    checks = [("html", c_html(code)), ("tokens", c_tokens(code, universe)),
              ("assets", c_assets(code, assets)), ("raw-hex", c_raw(css_of(path))),
              ("side-by-side", c_side_by_side(code)), ("reuse", c_reuse(code))]
    return checks

# ── cross-file checks ────────────────────────────────────────────────────────
SCAFFOLD = re.compile(r'sample|stage|showcaret|^vs-screen--|footer-demo')   # contact-sheet demo helpers, not component variants (footer-demo = responsive-preview mirror of the real .vs-footer)
def variant_parity(sheet, spec_paths):
    demo_mods = set(MODIFIER.findall(load(sheet)))
    documented = set()
    for p in spec_paths:
        documented |= set(MODIFIER.findall(load(p)))
    undoc = sorted(m for m in (demo_mods - documented) if not SCAFFOLD.search(m))
    return (not undoc), (f"all demo variants documented" if not undoc else f"variants in demo but undocumented in any spec: {undoc}")

def spec_completeness(spec_paths):
    """Each components-*.md must show HOW to build it: a Reference CSS block, a Markup block,
    and its variants/options. (When-to-use guidance is authoritative in 00-INDEX §1.5 + catalog.)"""
    incomplete = []
    for p in spec_paths:
        base = os.path.basename(p)
        if not base.startswith("components-"): continue
        s = load(p)
        missing = []
        if "```css" not in s: missing.append("no Reference CSS block")
        if "```html" not in s and "Markup" not in s: missing.append("no Markup block")
        if not re.search(r'(?i)variant|modifier|--[a-z]', s): missing.append("no variants/options documented")
        if missing: incomplete.append(f"{base}: {', '.join(missing)}")
    return (not incomplete), ("all component specs document build + variants" if not incomplete else "; ".join(incomplete))

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "app"
    assets, universe = asset_ds(), token_universe()

    if arg not in ("app", "web"):                    # single-file mode
        for name, (ok, det) in scan_file(arg, assets, universe):
            print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {det}")
        sys.exit(0)

    plat = arg
    if BUNDLE_MODE:   # flat bundle: platform is whatever the bundle is; specs + sheet at root
        sheets = glob.glob(os.path.join(SRC, "vs-*-contact-sheet.html"))
        sheet = sheets[0] if sheets else None
        plat = os.path.basename(sheet).split("-")[1] if sheet else "bundle"
        spec_paths = sorted(glob.glob(os.path.join(SRC, "*.md")))
    else:
        sheet = os.path.join(SRC, plat, f"vs-{plat}-contact-sheet.html")
        spec_paths = sorted(glob.glob(os.path.join(SRC, plat, "*.md")) + glob.glob(os.path.join(SRC, "shared", "*.md")))
    files = ([sheet] if sheet else []) + spec_paths

    print(f"VS harness — platform: {plat}  ({len(files)} files: contact sheet + {len(spec_paths)} specs)\n")
    all_ok = True
    for f in files:
        checks = scan_file(f, assets, universe)
        fails = [(n, d) for n, (ok, d) in checks if not ok]
        rel = os.path.relpath(f, SRC)
        if fails:
            all_ok = False
            print(f"  ✗ {rel}")
            for n, d in fails: print(f"      [{n}] {d}")
    # cross-file
    if sheet:
        ok, det = variant_parity(sheet, spec_paths)
        print(f"  {'✓' if ok else '✗'} variant parity (demo ↔ specs): {det}"); all_ok &= ok
    ok, det = spec_completeness(spec_paths)
    if not ok:
        all_ok = False
        print(f"  ✗ spec completeness:")
        for line in det.split("; "): print(f"      {line}")
    else:
        print(f"  ✓ spec completeness: {det}")
    print("\nRESULT:", "clean ✓" if all_ok else "FAILURES ✗")
    sys.exit(0 if all_ok else 1)

if __name__ == "__main__":
    main()
