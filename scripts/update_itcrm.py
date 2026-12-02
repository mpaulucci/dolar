"""Download the BCRA's daily ITCRM series and write a compact itcrm.json for the app.

Source: https://www.bcra.gob.ar/indices-de-tipo-de-cambio-multilateral/
Uses only the standard library (the xlsx is read as a zip of XML files).
"""
import datetime as dt
import io
import json
import re
import sys
import urllib.request
import zipfile

URL = "https://www.bcra.gob.ar/archivos/Pdfs/PublicacionesEstadisticas/itcrm-serie.xlsx"
OUT = "itcrm.json"
KEEP_DAYS = 400  # enough for the 12-month change


def main() -> int:
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (dolar-hoy updater)"})
    data = urllib.request.urlopen(req, timeout=60).read()
    sheet = zipfile.ZipFile(io.BytesIO(data)).read("xl/worksheets/sheet1.xml").decode("utf-8")

    # Sheet 1, "ITCRM y bilaterales": column A = Excel date serial, column B = ITCRM (base 17-12-15 = 100)
    series = []
    for row in re.finditer(r"<row [^>]*>(.*?)</row>", sheet, re.S):
        cells = {}
        for c in re.finditer(r'<c r="([A-Z]+)\d+"[^>]*?(?:/>|>(.*?)</c>)', row.group(1), re.S):
            v = re.search(r"<v>(.*?)</v>", c.group(2) or "")
            if v:
                cells[c.group(1)] = v.group(1)
        try:
            day = dt.date(1899, 12, 30) + dt.timedelta(days=int(float(cells["A"])))
            series.append((day.isoformat(), round(float(cells["B"]), 3)))
        except (KeyError, ValueError):
            continue  # header and note rows

    series.sort()
    if len(series) < 1000:
        print(f"Too few rows parsed ({len(series)}); the file layout may have changed.", file=sys.stderr)
        return 1

    since03 = [v for d, v in series if d >= "2003-01-01"]
    cur = series[-1][1]
    out = {
        "source": "BCRA, ITCRM diario (base 17-12-15 = 100)",
        "last": series[-1][0],
        "avg_since_2003": round(sum(since03) / len(since03), 1),
        # share of days since 2003 with a higher ITCRM, i.e. with a weaker peso than now
        "pct_days_weaker_since_2003": round(100 * sum(v > cur for v in since03) / len(since03), 1),
        "series": series[-KEEP_DAYS:],
    }
    with open(OUT, "w") as f:
        json.dump(out, f, separators=(",", ":"))
    print(f"ITCRM {cur} on {series[-1][0]}; {len(series)} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
