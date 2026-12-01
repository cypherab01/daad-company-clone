import requests, csv
base = "https://www2.daad.de/deutschland/studienangebote/international-programmes/api/solr/en/search.json"
p = {"degree[]": 2, "subjectGroup[]": 56, "lang[]": 2, "bgn[]": 1, "sort": 4, "limit": 100, "display": "list"}
rows, off = [], 0
while True:
    p["offset"] = off
    d = requests.get(base, params=p, timeout=30).json()
    batch = d.get("courses", [])
    if not batch: print("keys:", list(d.keys())); break
    rows += batch; off += 100
keys = sorted({k for r in rows for k in r})
with open("daad.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
print(len(rows), "programmes saved")
