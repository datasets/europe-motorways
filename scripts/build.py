"""Build the length of motorways in European countries, from Eurostat (CC BY 4.0).

Reads three Eurostat tables and keeps the raw answers in archive/ (not in git):
  road_if_motorwa  length of motorways at the end of each year
  reg_area3        land area
  demo_pjan        population on 1 January

Writes:
  data/motorways.csv        one row per country and year
  data/european-union.csv   the 27 EU countries added together, as Eurostat publishes it
  data/density.csv          latest year per country: motorway length for its land area and population

Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, ARCHIVE = ROOT / "data", ROOT / "archive"
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
HEADERS = {"User-Agent": "DataHub (datahub.io)"}

# Eurostat code: (name, ISO 3166 code, EU member today)
COUNTRIES = {
    "AL": ("Albania", "AL", "no"), "AT": ("Austria", "AT", "yes"), "BA": ("Bosnia and Herzegovina", "BA", "no"),
    "BE": ("Belgium", "BE", "yes"), "BG": ("Bulgaria", "BG", "yes"), "CH": ("Switzerland", "CH", "no"),
    "CY": ("Cyprus", "CY", "yes"), "CZ": ("Czechia", "CZ", "yes"), "DE": ("Germany", "DE", "yes"),
    "DK": ("Denmark", "DK", "yes"), "EE": ("Estonia", "EE", "yes"), "EL": ("Greece", "GR", "yes"),
    "ES": ("Spain", "ES", "yes"), "FI": ("Finland", "FI", "yes"), "FR": ("France", "FR", "yes"),
    "GE": ("Georgia", "GE", "no"), "HR": ("Croatia", "HR", "yes"), "HU": ("Hungary", "HU", "yes"),
    "IE": ("Ireland", "IE", "yes"), "IS": ("Iceland", "IS", "no"), "IT": ("Italy", "IT", "yes"),
    "LI": ("Liechtenstein", "LI", "no"), "LT": ("Lithuania", "LT", "yes"), "LU": ("Luxembourg", "LU", "yes"),
    "LV": ("Latvia", "LV", "yes"), "MD": ("Moldova", "MD", "no"), "ME": ("Montenegro", "ME", "no"),
    "MK": ("North Macedonia", "MK", "no"), "MT": ("Malta", "MT", "yes"), "NL": ("Netherlands", "NL", "yes"),
    "NO": ("Norway", "NO", "no"), "PL": ("Poland", "PL", "yes"), "PT": ("Portugal", "PT", "yes"),
    "RO": ("Romania", "RO", "yes"), "RS": ("Serbia", "RS", "no"), "SE": ("Sweden", "SE", "yes"),
    "SI": ("Slovenia", "SI", "yes"), "SK": ("Slovakia", "SK", "yes"), "TR": ("Turkey", "TR", "no"),
    "UA": ("Ukraine", "UA", "no"),
}
EU = "EU27_2020"
# Eurostat bars commercial reuse of data for countries outside the EU, EFTA and the official candidates,
# so the UK and Kosovo are left out for every year.
LEFT_OUT = {"XK", "UK"}
FLAGS = {"b": "break in series", "d": "definition differs", "e": "estimated",
         "i": "filled in by Eurostat or another EU agency", "p": "provisional", "m": "missing"}

# Changes in what is counted that Eurostat does not flag; sources in archive/PROVENANCE.md
UNFLAGGED_BREAKS = {
    ("DE", 1970): "East Germany appears to be included from this year, and earlier figures to be West Germany only (DataHub's reading of the totals; Eurostat does not say)",
    ("SK", 2020): "Expressways are counted as motorways from this year",
    ("UA", 1990): "Jumps from zero; Eurostat gives no reason, so earlier zeros may mean not counted",
    ("UA", 2013): "No figures for 2000 to 2012, and a much smaller network is counted from this year",
}
NOTES = {
    **UNFLAGGED_BREAKS,
    ("CZ", 2016): "Most expressways were reclassified as motorways at the start of 2016",
    ("CH", 1995): "Unusually large change; Eurostat gives no reason",
    ("CH", 1997): "Unusually large change; Eurostat gives no reason",
    ("EL", 2009): "Unusually large change; Eurostat gives no reason",
    ("HU", 2008): "Unusually large change; Eurostat gives no reason",
    ("IT", 2021): "Unusually large change; Eurostat gives no reason",
    ("LT", 2006): "Unusually large change; Eurostat gives no reason",
    ("PT", 1998): "Unusually large change; Eurostat gives no reason",
    ("TR", 1992): "Unusually large change; Eurostat gives no reason",
    ("ME", 2022): "Eurostat shows zero, although a 41 km section of motorway opened in July 2022",
    ("ME", 2023): "Eurostat shows zero, although a 41 km section of motorway opened in July 2022",
    ("ME", 2024): "Eurostat shows zero, although a 41 km section of motorway opened in July 2022",
}


def fetch(table, key, dims):
    """{(geo, year): (value, flags)} for one table; dims are the fixed dimensions every row must have."""
    url = f"{API}{table}/{key}?format=SDMX-CSV"
    for attempt in range(3):
        try:
            raw = urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=180).read()
            break
        except OSError:
            if attempt == 2:
                raise
            time.sleep(20)
    (ARCHIVE / f"{table}.csv").write_bytes(raw)
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
    want = {"DATAFLOW", "LAST UPDATE", "freq", "geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG", "CONF_STATUS"} | set(dims)
    assert set(reader.fieldnames) == want, f"{table}: columns are {reader.fieldnames}"
    out, seen = {}, set()
    for r in reader:
        assert r["freq"] == "A" and all(r[k] == v for k, v in dims.items()), f"{table}: unexpected row {r}"
        assert set(r["OBS_FLAG"]) <= set(FLAGS), f"{table}: unknown flag {r}"
        k = (r["geo"], int(r["TIME_PERIOD"]))
        assert k not in seen, f"{table}: {k} appears twice"
        seen.add(k)
        if r["OBS_VALUE"]:
            out[k] = (float(r["OBS_VALUE"]), r["OBS_FLAG"])
    return out


def num(v):
    return f"{v:.3f}".rstrip("0").rstrip(".")


def words(flags):
    return "; ".join(FLAGS[f] for f in flags)


def write(name, header, rows):
    with open(DATA / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


def main():
    DATA.mkdir(exist_ok=True)
    ARCHIVE.mkdir(exist_ok=True)
    km = fetch("road_if_motorwa", "A.MWAY.KM.", {"tra_infr": "MWAY", "unit": "KM"})
    found = {g for g, _ in km}
    assert found == set(COUNTRIES) | LEFT_OUT | {EU}, f"list of countries changed: {found ^ (set(COUNTRIES) | LEFT_OUT | {EU})}"
    km = {k: v for k, v in km.items() if k[0] not in LEFT_OUT}
    assert min(y for _, y in km) == 1963 and all(0 <= v < 40000 for (g, _), (v, _) in km.items() if g != EU)
    assert set(NOTES) <= set(km), "a year with a note has gone"

    rows, latest = [], {}
    for g, (name, iso, eu) in sorted(COUNTRIES.items(), key=lambda c: c[1][0]):
        series = 1
        for y in sorted(y for a, y in km if a == g):
            v, flag = km[g, y]
            if "b" in flag or (g, y) in UNFLAGGED_BREAKS:
                series += 1
            rows.append([name, iso, eu, y, num(v), series, flag, words(flag), NOTES.get((g, y), "")])
            latest[g] = y
    assert len(rows) >= 1960, len(rows)
    write("motorways.csv", ["country", "country_code", "eu_member", "year", "motorway_km", "series",
                            "flag", "flag_meaning", "note"], rows)

    members = [g for g, c in COUNTRIES.items() if c[2] == "yes"]
    assert len(members) == 27
    total = {y: v for (g, y), v in km.items() if g == EU}
    for y, (v, _) in total.items():  # where every country has a figure, they must add up to the total
        if all((g, y) in km for g in members):
            s = sum(km[g, y][0] for g in members)
            assert abs(s / v - 1) < 0.02, f"EU total {y}: {v} against {s}"
    write("european-union.csv", ["area", "year", "motorway_km", "flag", "flag_meaning"],
          [["European Union (27 countries)", y, num(v), f, words(f)] for y, (v, f) in sorted(total.items())])

    no_area = {"BA", "GE", "MD", "RS", "UA"}  # not in Eurostat's area table
    area = fetch("reg_area3", "A.L0008.KM2." + "+".join(sorted(set(COUNTRIES) - no_area)), {"landuse": "L0008", "unit": "KM2"})
    people = fetch("demo_pjan", "A.NR.TOTAL.T.", {"unit": "NR", "age": "TOTAL", "sex": "T"})
    out = []
    for g, y in latest.items():
        assert y >= 2023, f"{g}: latest figure is for {y}"
        v = km[g, y][0]
        a = [area[g, x][0] for x in sorted(x for b, x in area if b == g) if x <= y]
        p = people.get((g, y))
        out.append([COUNTRIES[g][0], COUNTRIES[g][1], COUNTRIES[g][2], y, num(v), num(a[-1]) if a else "", int(p[0]) if p else "",
                    f"{1000 * v / a[-1]:.1f}" if a else "", f"{100000 * v / p[0]:.1f}" if p else ""])
    assert len(out) == 40 and sum(r[7] != "" for r in out) >= 35 and sum(r[8] != "" for r in out) >= 37
    write("density.csv", ["country", "country_code", "eu_member", "year", "motorway_km", "land_area_km2", "population",
                          "km_per_1000_km2", "km_per_100000_people"], out)


if __name__ == "__main__":
    main()
