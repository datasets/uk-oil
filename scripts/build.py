"""Build UK crude oil and petroleum products: production, imports, exports and refining since 1970, from the
Department for Energy Security and Net Zero's Digest of UK Energy Statistics (DUKES), table 3.1.1.

The table's download address changes with each edition, so the build looks it up on the GOV.UK content API page
for DUKES chapter 3 (petroleum) and takes the attachment whose title contains "(DUKES 3.1.1)".
Thousand tonnes. Writes data/uk-oil.csv. Needs openpyxl. Run: python3 scripts/build.py
"""
import csv
import io
import json
import urllib.request
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
PAGE = "https://www.gov.uk/api/content/government/statistics/petroleum-chapter-3-digest-of-united-kingdom-energy-statistics-dukes"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
COLS = [  # (output column, start of the source header)
    ("crude_oil_imports", "Crude oil imports"), ("production", "Total indigenous production"),
    ("production_landward", "Landward indigenous production"), ("production_feedstocks", "Feedstocks indigenous production"),
    ("crude_oil_exports", "Crude oil exports"), ("refinery_throughput", "Refinery throughput"), ("refinery_output", "Refinery output"),
    ("oil_products_exports", "Oil products exports"), ("oil_products_imports", "Oil products imports"),
    ("inland_deliveries", "Inland deliveries [note"), ("crude_oil_net_exports", "Crude oil net exports"),
    ("oil_products_net_exports", "Oil products net exports"), ("total_net_exports", "Total net exports"),
]


def num(v):
    """Keep the source's two decimal places, without trailing zeros."""
    if not isinstance(v, (int, float)):
        return ""
    t = f"{round(v, 2):.2f}".rstrip("0").rstrip(".")
    return "0" if t == "-0" else t


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120).read()


def main():
    page = json.loads(get(PAGE))
    url = next(a["url"] for a in page["details"]["attachments"] if "(DUKES 3.1.1)" in a.get("title", ""))
    wb = openpyxl.load_workbook(io.BytesIO(get(url)), read_only=True, data_only=True)
    rows = list(wb["3.1.1"].iter_rows(values_only=True))
    hi = next(i for i, r in enumerate(rows) if r and r[0] == "Year")
    head = [" ".join(str(c or "").split()) for c in rows[hi]]
    idx = []
    for col, start in COLS:
        matches = [i for i, h in enumerate(head) if h.startswith(start)]
        assert len(matches) == 1, (start, head)
        idx.append(matches[0])
    out = []
    for r in rows[hi + 1:]:
        if r[0] is None or not str(r[0])[:4].isdigit():
            continue
        out.append([int(str(r[0])[:4]), *(num(r[i]) for i in idx)])
    years = [x[0] for x in out]
    assert years[0] == 1970 and years == list(range(1970, years[-1] + 1)), years[:3]
    with open(ROOT / "data" / "uk-oil.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", *(c for c, _ in COLS)])
        w.writerows(out)
    print(f"{len(out)} years, 1970-{years[-1]}, from {url}")


if __name__ == "__main__":
    main()
