#!/usr/bin/env python3
"""Build the unified unique-image work list for the deep catalog.

p1-p3: dedupe from INDEX.json (reuse already-extracted by-slide/ pixels).
p4:    extract Dior deck fresh (unzip + .rels slide->media mapping + filter).

Output: catalog/_build/worklist.json  (a flat list of unique-image entries)
"""
import json, os, re, zipfile, shutil, glob
import xml.etree.ElementTree as ET

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))      # .../images/catalog
IMAGES = os.path.abspath(os.path.join(ROOT, ".."))                          # .../images
LIB = os.path.abspath(os.path.join(IMAGES, ".."))                           # proposal_library
REPO = os.path.abspath(os.path.join(LIB, ".."))                             # repo root
BUILD = os.path.join(ROOT, "_build")
DIOR_MEDIA = os.path.join(BUILD, "dior_media")
os.makedirs(BUILD, exist_ok=True)

KEEP_EXT = {"png", "jpeg", "jpg", "gif"}
DROP_EXT = {"svg", "emf", "wmf", "wdp"}
MIN_BYTES = 5 * 1024

DECKS = {
    "p1": "Emanuele Bicocchi",
    "p2": "Karen Walker",
    "p3": "Tom Wood",
    "p4": "Dior",
}

def img_num(fname):
    m = re.search(r"image(\d+)", fname, re.I)
    return int(m.group(1)) if m else None

def ext_of(fname):
    return fname.rsplit(".", 1)[-1].lower()

entries = []  # each: id, proposal, deck, source(abs), ext, bytes, slides[]

# ---- p1-p3 from INDEX.json -------------------------------------------------
index = json.load(open(os.path.join(IMAGES, "INDEX.json")))
for prop in ("p1", "p2", "p3"):
    uniq = {}  # filename -> {slides:set, first_slide}
    for slide_str, files in index[prop].items():
        s = int(slide_str)
        for f in files:
            d = uniq.setdefault(f, {"slides": set(), "first": s})
            d["slides"].add(s)
            d["first"] = min(d["first"], s)
    for fname, d in uniq.items():
        n = img_num(fname)
        first = d["first"]
        src = os.path.join(IMAGES, "by-slide", prop, f"s{first:02d}", fname)
        if not os.path.exists(src):
            # fall back: search any slide folder that has it
            cand = glob.glob(os.path.join(IMAGES, "by-slide", prop, "s*", fname))
            src = cand[0] if cand else src
        entries.append({
            "id": f"{prop}i{n:03d}",
            "proposal": prop,
            "deck": DECKS[prop],
            "source": src,
            "ext": ext_of(fname),
            "bytes": os.path.getsize(src) if os.path.exists(src) else None,
            "slides": sorted(d["slides"]),
            "orig_name": fname,
        })

# ---- p4: extract Dior ------------------------------------------------------
PPTX = os.path.join(REPO, "handwritten_proposals", "WalktheChat_Dior_KOL+KOC_20251029_v1.pptx")
REL_NS = "{http://schemas.openxmlformats.org/package/2006/relationships}"

def local(tag):
    return tag.split("}")[-1]

if os.path.isdir(DIOR_MEDIA):
    shutil.rmtree(DIOR_MEDIA)
os.makedirs(DIOR_MEDIA, exist_ok=True)

with zipfile.ZipFile(PPTX) as z:
    names = z.namelist()
    # 1. presentation order: sldIdLst -> rId order
    pres = ET.fromstring(z.read("ppt/presentation.xml"))
    rid_order = []
    for el in pres.iter():
        if local(el.tag) == "sldId":
            rid = el.attrib.get(f"{{http://schemas.openxmlformats.org/officeDocument/2006/relationships}}id")
            if rid:
                rid_order.append(rid)
    # rId -> slideN.xml
    pres_rels = ET.fromstring(z.read("ppt/_rels/presentation.xml.rels"))
    rid_to_slide = {}
    for rel in pres_rels:
        if local(rel.tag) == "Relationship" and "slide" in rel.attrib.get("Type", "") and rel.attrib["Target"].startswith("slides/slide"):
            rid_to_slide[rel.attrib["Id"]] = os.path.basename(rel.attrib["Target"])  # slideN.xml
    ordered_slides = [rid_to_slide[r] for r in rid_order if r in rid_to_slide]

    # 2. per-slide media via slide rels
    media_to_slides = {}  # media basename -> set(display_slide)
    for disp_idx, slide_xml in enumerate(ordered_slides, start=1):
        rel_path = f"ppt/slides/_rels/{slide_xml}.rels"
        if rel_path not in names:
            continue
        rels = ET.fromstring(z.read(rel_path))
        for rel in rels:
            if local(rel.tag) != "Relationship":
                continue
            if "image" not in rel.attrib.get("Type", ""):
                continue
            target = rel.attrib["Target"]  # ../media/imageNN.ext
            base = os.path.basename(target)
            media_to_slides.setdefault(base, set()).add(disp_idx)

    # 3. filter + extract kept media
    for base, slides in media_to_slides.items():
        e = ext_of(base)
        member = f"ppt/media/{base}"
        if member not in names:
            continue
        size = z.getinfo(member).file_size
        if e in DROP_EXT or e not in KEEP_EXT or size < MIN_BYTES:
            continue
        out = os.path.join(DIOR_MEDIA, base)
        with z.open(member) as fsrc, open(out, "wb") as fdst:
            shutil.copyfileobj(fsrc, fdst)
        n = img_num(base)
        entries.append({
            "id": f"p4i{n:03d}",
            "proposal": "p4",
            "deck": DECKS["p4"],
            "source": out,
            "ext": e if e != "jpg" else "jpeg",
            "bytes": size,
            "slides": sorted(slides),
            "orig_name": base,
        })

entries.sort(key=lambda x: (x["proposal"], img_num(x["orig_name"])))
json.dump(entries, open(os.path.join(BUILD, "worklist.json"), "w"), indent=2)

# summary
from collections import Counter
by_prop = Counter(e["proposal"] for e in entries)
print("total unique images:", len(entries))
for p in ("p1", "p2", "p3", "p4"):
    print(f"  {p} ({DECKS[p]}): {by_prop[p]}")
print("dior kept media dir:", DIOR_MEDIA)
print("worklist:", os.path.join(BUILD, "worklist.json"))
