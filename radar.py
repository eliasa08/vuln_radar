"""VulnRadar: κατεβάζει CISA KEV και FIRST EPSS, τα ενώνει σε SQLite και εξάγει JSON."""
import json
import sqlite3
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
KEV = [
    "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
    "https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json",
]
EPSS = "https://api.first.org/data/v1/epss?cve="


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "VulnRadar"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def fetch_kev():
    for url in KEV:
        try:
            return get(url)["vulnerabilities"]
        except (OSError, ValueError, KeyError) as error:
            print(f"Αποτυχία {url}: {error}", file=sys.stderr)
    sys.exit("Δεν κατέβηκε ο κατάλογος KEV.")


def fetch_epss(ids):
    scores = {}
    try:
        for start in range(0, len(ids), 100):
            for row in get(EPSS + ",".join(ids[start:start + 100]))["data"]:
                scores[row["cve"]] = float(row["epss"])
    except (OSError, ValueError, KeyError) as error:
        print(f"Προειδοποίηση: ελλιπή δεδομένα EPSS ({error})", file=sys.stderr)
    return scores


def build(kev, epss, path=":memory:"):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.executescript((ROOT / "schema.sql").read_text(encoding="utf-8"))
    with db:
        db.executemany("INSERT INTO vulns VALUES (?,?,?,?,?,?,?)", [(
            v["cveID"], v["vendorProject"], v["product"], v["vulnerabilityName"],
            v["dateAdded"], v.get("knownRansomwareCampaignUse") == "Known",
            epss.get(v["cveID"])) for v in kev])
    rows = db.execute("SELECT * FROM ranked ORDER BY score DESC, added DESC")
    return [dict(row) for row in rows]


if __name__ == "__main__":
    kev = fetch_kev()
    rows = build(kev, fetch_epss([v["cveID"] for v in kev]))
    (ROOT / "web" / "data.json").write_text(json.dumps(rows), encoding="utf-8")
    print(f"Έτοιμο: {len(rows)} πραγματικές ευπάθειες στο web/data.json")
