#!/usr/bin/env python3
"""Resolve DOIs via OpenAlex, build piezOpen keys, try every open-access PDF location.

Usage: fetch_oa.py dois.txt outdir report.tsv
  dois.txt: one DOI per line (# comments allowed)
  outdir:   fresh directory for downloads (untrusted data) - verified PDFs saved as <key>.pdf
Report TSV: key, status (fetched|no-oa|blocked), doi, year, authors, title, venue, license, url_tried
Keys follow CLAUDE.md: firstauthorYEARword (lowercase, ascii).
"""
import json, os, re, subprocess, sys, unicodedata, urllib.request

API = "https://api.openalex.org/works/doi:"
STOP = {"a", "an", "the", "of", "for", "and", "on", "in", "to", "with", "by", "using", "based", "toward", "towards",
        "via", "from", "at", "as", "novel", "new", "study", "development", "design"}


def ascii_(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


def key_for(w):
    auths = w.get("authorships") or []
    last = "anon"
    if auths:
        name = auths[0]["author"]["display_name"] or "anon"
        last = re.sub(r"[^a-z]", "", ascii_(name.split()[-1]).lower()) or "anon"
    words = [re.sub(r"[^a-z0-9]", "", ascii_(t).lower()) for t in (w.get("display_name") or "").split()]
    word = next((t for t in words if t and t not in STOP and not t.isdigit()), "paper")
    return f"{last}{w.get('publication_year')}{word}"


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "piezOpen-fetch/0.1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def try_pdf(url, dest):
    r = subprocess.run(["curl", "-sSL", "-m", "90", "-A", "Mozilla/5.0", "-o", dest, url], capture_output=True)
    if r.returncode != 0 or not os.path.exists(dest):
        return False
    kind = subprocess.run(["file", "-b", dest], capture_output=True, text=True).stdout
    if kind.startswith("PDF document"):
        return True
    os.remove(dest)
    return False


def main():
    dois_file, outdir, report = sys.argv[1:4]
    os.makedirs(outdir, exist_ok=True)
    rows = []
    for doi in [l.strip() for l in open(dois_file) if l.strip() and not l.startswith("#")]:
        try:
            w = get_json(API + doi)
        except Exception as e:  # noqa
            rows.append(["?", f"openalex-error {e}", doi, "", "", "", "", "", ""]); continue
        key = key_for(w)
        locs = [l for l in (w.get("locations") or []) if l.get("pdf_url")]
        best = w.get("best_oa_location") or {}
        if best.get("pdf_url"):
            locs.insert(0, best)
        status, tried, lic = ("no-oa" if not locs else "blocked"), "", ""
        for l in locs:
            tried = l["pdf_url"]
            if try_pdf(tried, os.path.join(outdir, key + ".pdf")):
                status, lic = "fetched", l.get("license") or ""
                break
        auths = ", ".join(a["author"]["display_name"] for a in (w.get("authorships") or [])[:4])
        if len(w.get("authorships") or []) > 4:
            auths += " et al."
        venue = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
        rows.append([key, status, doi, w.get("publication_year"), auths, w.get("display_name"), venue,
                     lic or (best.get("license") or ""), tried])
        print(f"{status:8} {key:40} {doi}", file=sys.stderr)
    with open(report, "w") as f:
        f.write("key\tstatus\tdoi\tyear\tauthors\ttitle\tvenue\tlicense\turl_tried\n")
        for r in rows:
            f.write("\t".join(str(x).replace("\t", " ") for x in r) + "\n")


if __name__ == "__main__":
    main()
