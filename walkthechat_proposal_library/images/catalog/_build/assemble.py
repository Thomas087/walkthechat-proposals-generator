#!/usr/bin/env python3
"""Assemble the deep catalog: rich filenames + copies + catalog.json + CATALOG.md."""
import json, os, re, glob, shutil, subprocess
from collections import Counter, defaultdict

BUILD = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.abspath(os.path.join(BUILD, ".."))            # .../images/catalog
PPTX_REF = "handwritten_proposals/WalktheChat_Dior_KOL+KOC_20251029_v1.pptx"

TAX = ["product","product-on-model","editorial","brand-logo","content-cover",
       "platform-ui","kol-koc","chart","diagram","map","team-office","other"]

worklist = {e["id"]: e for e in json.load(open(os.path.join(BUILD, "worklist.json")))}
analysis = {}
for f in glob.glob(os.path.join(BUILD, "analysis", "batch_*.json")):
    for r in json.load(open(f)):
        analysis[r["id"]] = r

def slug(s, maxwords=None, maxlen=60):
    s = (s or "").lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    if maxwords:
        s = "-".join(s.split("-")[:maxwords])
    if len(s) > maxlen:
        s = s[:maxlen].rstrip("-")
    return s or "untitled"

def dims(path):
    try:
        out = subprocess.check_output(
            ["sips", "-g", "pixelWidth", "-g", "pixelHeight", path],
            text=True, stderr=subprocess.DEVNULL)
        w = int(re.search(r"pixelWidth:\s*(\d+)", out).group(1))
        h = int(re.search(r"pixelHeight:\s*(\d+)", out).group(1))
        return w, h
    except Exception:
        return None, None

# clean any prior run output (catalog files only, never _build)
for old in glob.glob(os.path.join(CATALOG, "*")):
    if os.path.basename(old) == "_build":
        continue
    os.remove(old) if os.path.isfile(old) else shutil.rmtree(old)

records = []
for img_id, e in worklist.items():
    a = analysis[img_id]
    src = e["source"]
    w, h = dims(src)
    orient = "square" if (w and h and w == h) else ("landscape" if (w and h and w > h) else ("portrait" if w else None))
    brand = (a.get("brand") or "generic").strip()
    brand_slug = slug(brand) if brand.lower() != "generic" else "generic"
    typ = a["type"] if a["type"] in TAX else "other"
    desc_slug = slug(a["description"], maxwords=7, maxlen=55)
    fname = f"{brand_slug}__{typ}__{desc_slug}__{img_id}.{e['ext']}"
    shutil.copyfile(src, os.path.join(CATALOG, fname))
    source_ref = (f"{PPTX_REF}#media/{e['orig_name']}" if e["proposal"] == "p4"
                  else f"by-slide/{e['proposal']}/s{min(e['slides']):02d}/{e['orig_name']}")
    records.append({
        "id": img_id,
        "file": fname,
        "source": source_ref,
        "proposal": e["proposal"],
        "deck": e["deck"],
        "brand": brand,
        "type": typ,
        "description": a["description"],
        "tags": a.get("tags", []),
        "slides": e["slides"],
        "width": w, "height": h, "orientation": orient,
        "ext": e["ext"], "bytes": e["bytes"],
    })

records.sort(key=lambda r: (r["proposal"], int(re.search(r"i(\d+)", r["id"]).group(1))))
json.dump(records, open(os.path.join(CATALOG, "catalog.json"), "w"), indent=2, ensure_ascii=False)

# ---- CATALOG.md ----
DECK_ORDER = ["p1","p2","p3","p4"]
DECK_NAME = {r["proposal"]: r["deck"] for r in records}
lines = ["# WalktheChat Slide-Image Catalog", "",
         f"Deep, metadata-rich extraction of **{len(records)} unique images** across "
         "four proposal decks (Emanuele Bicocchi, Karen Walker, Tom Wood, Dior). "
         "Each file is named `{brand}__{type}__{description}__{provenance}.ext`. "
         "Machine-readable metadata: [`catalog.json`](catalog.json).", "",
         "Generated additively alongside the original `../by-slide/` extraction; the original is unchanged.", ""]

# summary
lines += ["## Summary", "", "| Deck | Images |", "|---|---|"]
bp = Counter(r["proposal"] for r in records)
for p in DECK_ORDER:
    lines.append(f"| {DECK_NAME.get(p,p)} ({p}) | {bp[p]} |")
lines.append(f"| **Total** | **{len(records)}** |")
lines += ["", "| Type | Count |", "|---|---|"]
bt = Counter(r["type"] for r in records)
for t in TAX:
    if bt[t]:
        lines.append(f"| {t} | {bt[t]} |")
lines += ["", "**Top brands featured:**", ""]
bb = Counter(r["brand"] for r in records if r["brand"].lower() != "generic")
lines.append(", ".join(f"{b} ({c})" for b, c in bb.most_common(20)) or "—")
lines.append("")

# per-deck, per-type galleries
for p in DECK_ORDER:
    deck_recs = [r for r in records if r["proposal"] == p]
    if not deck_recs:
        continue
    lines += ["", f"## {DECK_NAME[p]} ({p})", ""]
    by_type = defaultdict(list)
    for r in deck_recs:
        by_type[r["type"]].append(r)
    for t in TAX:
        if t not in by_type:
            continue
        lines += [f"### {t} ({len(by_type[t])})", "",
                  "| Preview | Brand | Description | Slides | Dim |",
                  "|---|---|---|---|---|"]
        for r in sorted(by_type[t], key=lambda r: r["id"]):
            dim = f'{r["width"]}×{r["height"]}' if r["width"] else "?"
            slides = ",".join(map(str, r["slides"]))
            desc = r["description"].replace("|", "\\|")
            lines.append(f'| ![]({r["file"]}) | {r["brand"]} | {desc} | {slides} | {dim} |')
        lines.append("")

open(os.path.join(CATALOG, "CATALOG.md"), "w").write("\n".join(lines))

print("records:", len(records))
print("copied files:", len([f for f in os.listdir(CATALOG) if os.path.isfile(os.path.join(CATALOG,f)) and not f.endswith(('.json','.md'))]))
print("by type:", dict(bt))
print("wrote catalog.json + CATALOG.md to", CATALOG)
