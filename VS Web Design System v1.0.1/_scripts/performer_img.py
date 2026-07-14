#!/usr/bin/env python3
"""
performer_img.py — VS performer image helper for prototyping.

PURE / OFFLINE by design. This script never hits the network (project rule: only
WebSearch / web_fetch / Claude-in-Chrome may fetch URLs). It reads the verified
catalog and turns performer names into ready-to-use Cloudinary URLs at the right
size for whatever component is being built, and picks a VARIED sample for
card-dense layouts.

If a performer isn't in the catalog, `resolve` prints the exact scrape steps to
run (see shared/performer-images.md), after which the new entry is appended to
the catalog and is instant forever after (the hybrid model).

Usage:
  python performer_img.py resolve "taylor swift" --placement marketing-4x5
  python performer_img.py pick 8 --category sports          # varied, no repeats
  python performer_img.py pick 12 --placement thumb         # mixed across all types
  python performer_img.py build hero/event/... 800 1000
  python performer_img.py list [--category concerts]
  python performer_img.py placements
"""
import argparse, json, os, sys, random, re

HERE = os.path.dirname(os.path.abspath(__file__))
# Layout detection — the script ships inside every package (Phase 2, July 2026):
#   repo:              _scripts/ beside "VS Design System v1.0.1"/shared/assets/
#   combined package:  _scripts/ at the package root, catalog at shared/assets/
#   flat bundle:       _scripts/ at the bundle root, catalog at assets/
CATALOG = next((p for p in (
    os.path.normpath(os.path.join(HERE, "..", "VS Design System v1.0.1", "shared", "assets", "performer-catalog.json")),
    os.path.normpath(os.path.join(HERE, "..", "shared", "assets", "performer-catalog.json")),
    os.path.normpath(os.path.join(HERE, "..", "assets", "performer-catalog.json")),
) if os.path.isfile(p)), None)
if CATALOG is None:
    sys.exit("performer-catalog.json not found relative to this script — package incomplete?")

TEMPLATE = ("https://media.vsstatic.com/image/upload/"
            "if_fc_gte_1/g_auto,q_auto,c_fill,w_{w},h_{h}/"
            "if_else/g_center,q_auto,c_fill,w_{w},h_{h}/"
            "if_end/dpr_auto,f_auto/{asset}")


def load():
    with open(CATALOG) as f:
        return json.load(f)


def build(asset, w, h):
    """Construct a Cloudinary URL for an asset path at any size."""
    return TEMPLATE.format(w=int(w), h=int(h), asset=asset.lstrip("/"))


def _norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def find(name, cat=None):
    data = load()
    q = _norm(name)
    best = None
    for p in data["performers"]:
        if cat and p["category"] != cat:
            continue
        n = _norm(p["name"])
        if n == q:
            return p
        if q and (q in n or n in q):
            best = best or p
    return best


def urls_for(entry, placements=None):
    """Return {placement: url} for an entry across placements (all if None)."""
    data = load()
    pls = data["placements"]
    keys = placements or [k for k in pls if not k.startswith("_")]
    out = {}
    for k in keys:
        if k in pls and not k.startswith("_"):
            out[k] = build(entry["asset"], pls[k]["w"], pls[k]["h"])
    return out


def pick(n, category=None, kinds=None, seed=None):
    """
    Return n performers maximizing variety — round-robins across variety keys
    (category + group) so a dense page never clusters the same team/genre.
    Deterministic when `seed` is given.
    """
    data = load()
    pool = [p for p in data["performers"]
            if (not category or p["category"] == category)
            and (not kinds or p["kind"] in kinds)]
    rng = random.Random(seed)
    buckets = {}
    for p in pool:
        buckets.setdefault(f'{p["category"]}/{p.get("group","")}', []).append(p)
    for b in buckets.values():
        rng.shuffle(b)
    order = list(buckets.keys())
    rng.shuffle(order)
    out, i = [], 0
    while len(out) < min(n, len(pool)):
        b = buckets[order[i % len(order)]]
        if b:
            out.append(b.pop())
        i += 1
        if i > 10000:
            break
    return out


SCRAPE_STEPS = """\
Not in catalog — scrape once, then append to performer-catalog.json (hybrid):
  1. WebSearch '<name> tickets Vivid Seats'  (allowed_domains: vividseats.com)
       -> top hit is https://www.vividseats.com/<slug>/performer/<id>
  2. SPORTS / CONCERT / THEATER / COMEDY  ->  web_fetch that URL; copy the hero
       <img> src, keep the '...hero/event/<category>/<id>-<slug>/<file>.jpg' part.
     FESTIVAL (no visible hero) -> open in Claude-in-Chrome, then grep the DOM:
       [...document.documentElement.outerHTML.matchAll(
          /hero\\\\/event\\\\/[a-z0-9\\\\-\\\\/]+?\\\\.jpg/gi)]
  3. Copy the asset path EXACTLY (assets-as-is — keep any quirks/typos).
  4. Add {name,id,category,group,kind,resolve,asset} to performer-catalog.json.
Then re-run this command; it will resolve instantly from now on.\
"""


def main():
    ap = argparse.ArgumentParser(description="VS performer image helper")
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("resolve", help="name -> URLs")
    r.add_argument("name")
    r.add_argument("--category")
    r.add_argument("--placement", help="single placement; omit for all")

    pk = sub.add_parser("pick", help="varied sample for dense layouts")
    pk.add_argument("n", type=int)
    pk.add_argument("--category")
    pk.add_argument("--kinds", help="comma list, e.g. team,event")
    pk.add_argument("--placement", default="thumb")
    pk.add_argument("--seed", type=int)

    b = sub.add_parser("build", help="asset + w h -> URL")
    b.add_argument("asset"); b.add_argument("w", type=int); b.add_argument("h", type=int)

    ls = sub.add_parser("list", help="list catalog"); ls.add_argument("--category")
    sub.add_parser("placements", help="show placement presets")

    a = ap.parse_args()

    if a.cmd == "resolve":
        e = find(a.name, a.category)
        if not e:
            print(f'"{a.name}" ', end=""); print(SCRAPE_STEPS); sys.exit(2)
        pls = [a.placement] if a.placement else None
        print(json.dumps({"name": e["name"], "category": e["category"],
                          "urls": urls_for(e, pls)}, indent=2))

    elif a.cmd == "pick":
        kinds = a.kinds.split(",") if a.kinds else None
        chosen = pick(a.n, a.category, kinds, a.seed)
        data = load(); pl = data["placements"][a.placement]
        for e in chosen:
            print(f'{e["name"]:<34} {e["category"]:<9} {e.get("group",""):<10} '
                  f'{build(e["asset"], pl["w"], pl["h"])}')

    elif a.cmd == "build":
        print(build(a.asset, a.w, a.h))

    elif a.cmd == "list":
        for e in load()["performers"]:
            if a.category and e["category"] != a.category:
                continue
            print(f'{e["name"]:<34} {e["category"]:<9} {e.get("group","")}')

    elif a.cmd == "placements":
        for k, v in load()["placements"].items():
            if not k.startswith("_"):
                print(f'{k:<15} {v["w"]}x{v["h"]:<6} {v["ratio"]:<6} {v["use"]}')


if __name__ == "__main__":
    main()
