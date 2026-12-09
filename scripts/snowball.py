#!/usr/bin/env python3
"""Citation snowballing via OpenAlex: references (backward) + citing works (forward) of seed DOIs,
scored for relevance to DIY piezo transducer fabrication.

Usage: snowball.py seeds.txt out.tsv [--min-score 3]
  seeds.txt: one DOI per line (# comments allowed)
Output TSV columns: score, year, doi, title, venue, is_oa, oa_pdf_url, landing_url, via (seed DOIs), direction
No API key or e-mail is sent (anonymous OpenAlex access).
"""
import argparse, json, re, sys, time, urllib.parse, urllib.request

API = "https://api.openalex.org"
UA = {"User-Agent": "piezOpen-snowball/0.1"}

# weighted keywords, matched on title + abstract (lowercase)
POS = {
    r"transducer": 2, r"piezo": 2, r"\bpzt\b": 2, r"fabricat": 2, r"low[- ]cost": 3, r"open[- ]source": 3,
    r"3d[- ]print": 3, r"rapid prototyp": 3, r"matching layer": 3, r"backing": 2, r"tungsten": 2,
    r"alumina": 1, r"epoxy": 1, r"\barray\b": 1, r"linear array": 2, r"ring array": 2, r"2[- ]?d array": 2,
    r"1-3 composite|piezocomposite": 2, r"dicing|dice-and-fill": 2, r"flexible (printed )?circuit|flex(ible)? pcb|\bpcb\b": 2,
    r"lens": 1, r"focus": 1, r"immersion": 2, r"single[- ]element": 2, r"ultrasound tomography|ultrasonic tomography": 1,
    r"acoustic impedance": 1, r"hydrophone": 1, r"\bklm\b": 2, r"characteri[sz]ation": 1, r"accessible|diy|in-house": 2,
}
NEG = {r"\bghz\b": -3, r"cmut": -2, r"pmut": -2, r"energy harvest": -4, r"airborne|in air": -2, r"\bmems\b": -2,
       r"(2|3|4|5)\d mhz|[1-9]\d\d mhz": -3, r"haptic": -3, r"levitation": -2, r"wearable": -1}
SCOPE = re.compile(r"transducer|piezo|pzt|ultrason|ultrasound|acoustic", re.I)


def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.load(r)
        except Exception as e:  # noqa
            if i == tries - 1:
                print(f"! {url}: {e}", file=sys.stderr)
                return None
            time.sleep(2 * (i + 1))


def abstract(w):
    inv = w.get("abstract_inverted_index") or {}
    pos = [(p, t) for t, ps in inv.items() for p in ps]
    return " ".join(t for _, t in sorted(pos))


def score(w):
    text = ((w.get("display_name") or "") + " " + abstract(w)).lower()
    if not SCOPE.search(text):
        return -99
    s = sum(v for k, v in POS.items() if re.search(k, text))
    s += sum(v for k, v in NEG.items() if re.search(k, text))
    return s


def works_by_ids(ids):
    out = []
    for i in range(0, len(ids), 50):
        chunk = "|".join(x.split("/")[-1] for x in ids[i:i + 50])
        d = get(f"{API}/works?filter=openalex:{chunk}&per-page=50")
        out += (d or {}).get("results", [])
    return out


def citing(wid, cap=400):
    out, cursor = [], "*"
    while cursor and len(out) < cap:
        d = get(f"{API}/works?filter=cites:{wid}&per-page=200&cursor={urllib.parse.quote(cursor)}")
        if not d:
            break
        out += d["results"]
        cursor = d["meta"].get("next_cursor")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seeds"); ap.add_argument("out"); ap.add_argument("--min-score", type=int, default=3)
    a = ap.parse_args()
    seeds = [l.strip() for l in open(a.seeds) if l.strip() and not l.startswith("#")]
    found = {}  # id -> (work, set(via), set(direction))
    seed_ids = set()
    for doi in seeds:
        w = get(f"{API}/works/doi:{doi}")
        if not w:
            continue
        seed_ids.add(w["id"])
        print(f"seed {doi}: refs={len(w.get('referenced_works', []))} cited_by={w.get('cited_by_count')}", file=sys.stderr)
        for direction, ws in (("ref", works_by_ids(w.get("referenced_works", []))), ("cited-by", citing(w["id"].split("/")[-1]))):
            for x in ws:
                e = found.setdefault(x["id"], [x, set(), set()])
                e[1].add(doi); e[2].add(direction)
    rows = []
    for wid, (w, via, dirs) in found.items():
        if wid in seed_ids:
            continue
        s = score(w) + 2 * (len(via) - 1)  # bonus for being linked to several seeds
        if s < a.min_score:
            continue
        oa = w.get("best_oa_location") or {}
        venue = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
        rows.append([s, w.get("publication_year"), (w.get("doi") or "").replace("https://doi.org/", ""),
                     (w.get("display_name") or "").replace("\t", " "), venue,
                     (w.get("open_access") or {}).get("is_oa"), oa.get("pdf_url") or "", oa.get("landing_page_url") or "",
                     ";".join(sorted(via)), ",".join(sorted(dirs))])
    rows.sort(key=lambda r: (-r[0], -(r[1] or 0)))
    with open(a.out, "w") as f:
        f.write("score\tyear\tdoi\ttitle\tvenue\tis_oa\toa_pdf_url\tlanding_url\tvia\tdirection\n")
        for r in rows:
            f.write("\t".join(str(x) for x in r) + "\n")
    print(f"{len(found)} candidates, {len(rows)} kept (score >= {a.min_score}) -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
