"""Builds src/catalog.js from a snapshot of Kapiva's public lab-reports API.

Usage: python scripts/build_catalog.py <reports.json>
reports.json maps UC code -> {skuName, apiName, batches:[{batchNumber, reportLink}]}
(made by fetching https://dashboard.kapiva.tech/kapiva/lab-reports?productId=<UC code>
for every SKU in "D2C skus.xlsx"). Only SKUs with at least one report are kept.

Categories are the concern categories on kapiva.in. The SKU list has no category
column, so each SKU is placed by keywords in its name (first match wins).
"""
import json, re, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CATEGORIES = [  # (id, name, kapiva.in URL, keywords)
    ("womens-health", "Women's Health", "https://kapiva.in/solution/womens-health/",
     ["SHATAVARI", "HER FOODS", "PMOS", "LACTA", "FEMININE"]),
    ("sugar-management", "Sugar Management", "https://kapiva.in/solution/sugar-management/",
     ["DIA FREE", "DIA FOODS", "KARELA", "JAMUN", "GLUCO", "MADHUNASHINI", "NISHAMALAKI", "SUGAR FREE"]),
    ("pain-management", "Pain Management", "https://kapiva.in/",
     ["PAIN", "ARTHO", "RECOVERY XPERT", "KNEE"]),
    ("heart-health", "Heart Health", "https://kapiva.in/solution/heart-health/",
     ["CHOLEST", "BP ", "BP-", "HEART", "ARJUN"]),
    ("liver-health", "Liver Health", "https://kapiva.in/solution/liver-health/",
     ["LIVER", "DIGESTI"]),
    ("kids-nutrition", "Kids Nutrition", "https://kapiva.in/solution/kids-nutrition/",
     ["HAPPI CHAMPS", "KIDS"]),
    ("skin-hair", "Skin & Hair", "https://kapiva.in/solution/skin-hair/",
     ["SKIN", "HAIR", "FACE", "KUMKUMADI", "HENNA", "INDIGO", "BHRINGRAJ", "SHIKAKAI", "REETHA",
      "MULTANI", "GLOW", "ACNE", "LOTION", "SERUM", "COMB"]),
    ("gym-fitness", "Gym & Fitness", "https://kapiva.in/solution/gym-fitness/",
     ["PROTEIN", "GYM", "PEANUT BUTTER", "WHEY", "CREATINE"]),
    ("energy", "Energy", "https://kapiva.in/solution/energy/",
     ["SHILAJIT", "SHILAJEET", "ASHWAGANDHA", "HFE", "GOKSHURA"]),
    ("daily-ayurveda-grocery", "Daily Ayurveda & Grocery", "https://kapiva.in/solution/daily-ayurveda-grocery/", []),
]

# Products that already have photos and kapiva.in links in the prototype
KNOWN = {
    "CAP114": ("assets/products/CAP114-front.jpg", "https://www.kapiva.in/mens-health/shilajit-gold-capsules-60-caps/", ["Heavy metals", "Microbiology"]),
    "MIS033": ("assets/products/SHR20-front.jpg", "https://www.kapiva.in/mens-health/kapiva-himalayan-shilajit-resin-20g/", None),
    "JUI122": ("assets/products/DFJ-front.jpg", "https://www.kapiva.in/kapiva-dia-free-juice-1-l/", None),
    "JUI119": ("assets/products/KJJ-front.jpg", "https://www.kapiva.in/diabetes-care/kapiva-karela-jamun-juice-1-l/", None),
    "CAP128": ("assets/products/DFT-front.jpg", "https://www.kapiva.in/blood-sugar-chronic-care/dia-free-capsules-helps-manage-sugar-levels/", None),
}

SMALL = {"OF", "AND", "WITH", "FOR", "IN"}
KEEP_UPPER = {"1L", "BP", "KSM-66", "A2", "ACV", "HFE", "1L", "2X", "10G", "20G", "25G", "30G", "40G", "60N", "30N", "10N", "4N"}


def clean_name(raw):
    s = re.sub(r"\s+", " ", raw).strip()
    s = re.sub(r"^KAPIVA\s+", "", s, flags=re.I)
    s = re.sub(r"_[A-Za-z0-9() ]*$", "", s)          # trailing _599 / _UMA / _AYU price or channel tags
    s = re.sub(r"\(\d{4}\)$", "", s).replace("_", " ").strip()
    words = []
    for w in s.split(" "):
        u = w.upper()
        if u in KEEP_UPPER or re.fullmatch(r"\d+[A-Z]{0,4}", u):
            words.append(u.replace("GRMS", "g").replace("GM", "g") if not u.isdigit() else u)
        elif u in SMALL and words:
            words.append(u.lower())
        else:
            words.append(w[:1].upper() + w[1:].lower())
    return " ".join(words).strip(" -")


def category_for(name):
    u = " " + name.upper() + " "
    for cid, cname, url, kws in CATEGORIES:
        if any(k in u for k in kws):
            return cid
    return CATEGORIES[-1][0]


def main(src):
    data = json.load(open(src, encoding="utf-8"))
    cats = {cid: {"id": cid, "name": cname, "url": url, "products": []} for cid, cname, url, _ in CATEGORIES}
    n_sku = n_batch = 0
    for code, v in data.items():
        batches = v.get("batches") or []
        if not batches:
            continue
        raw = v.get("skuName") or v.get("apiName") or code
        img, url, tests = KNOWN.get(code, (None, None, None))
        name = clean_name(raw)
        prod = {
            "id": code, "name": name, "sku": raw,
            "img": img, "url": url or "https://www.kapiva.in/search.php?search_query=" + re.sub(r"\s+", "+", name),
            "tests": tests or ["Lab report"],
            "batches": [b["batchNumber"] for b in batches],
            "pdfs": {b["batchNumber"]: b["reportLink"] for b in batches},
        }
        cats[category_for(raw)]["products"].append(prod)
        n_sku += 1; n_batch += len(batches)
    out = [c for c in cats.values() if c["products"]]
    for c in out:
        c["products"].sort(key=lambda p: (-len(p["batches"]), p["name"]))
    js = ("/* Generated by scripts/build_catalog.py from Kapiva's public lab-reports API. Do not edit by hand.\n"
          f"   Snapshot: {date.today().isoformat()} · {n_sku} SKUs with reports · {n_batch} batch reports. */\n"
          f"window.KAPIVA_SNAPSHOT = {json.dumps({'date': date.today().isoformat(), 'categories': out}, ensure_ascii=False, separators=(',', ':'))};\n")
    (ROOT / "src" / "catalog.js").write_text(js, encoding="utf-8")
    print(f"catalog.js: {len(out)} categories, {n_sku} SKUs, {n_batch} batches")
    for c in out:
        print(f"  {c['name']}: {len(c['products'])} SKUs, {sum(len(p['batches']) for p in c['products'])} batches")


if __name__ == "__main__":
    main(sys.argv[1])
