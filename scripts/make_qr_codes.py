#!/usr/bin/env python3
"""QR codes for the final report: one to the report itself, one per teammate's LinkedIn.

    python scripts/make_qr_codes.py        # writes report/figures/qr/*.png (needs: pip install segno)
"""
from pathlib import Path

import segno

OUT = Path(__file__).resolve().parents[1] / "report" / "figures" / "qr"
LINKS = {
    "report": "https://github.com/FIN-556-Market-Microstructures/group_1/blob/main/FINAL_REPORT.md",
    "devminda": "https://www.linkedin.com/in/devminda-abeynayake/",
    "mustafa": "https://www.linkedin.com/in/mustafawaqar/",
    "parker": "https://www.linkedin.com/in/parker-boyce-125005251/",
    "lanting": "https://www.linkedin.com/in/lanting-li-126551380/",
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, url in LINKS.items():
        segno.make(url, error="m").save(OUT / f"{name}.png", scale=10, border=2, dark="#0b0b0b")
        print(f"  {name}.png -> {url}")
