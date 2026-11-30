#!/usr/bin/env python3
"""publish_kk_to_zenodo.py -- deposit the WP-KK1/KK2/KK3 report and its reproducibility archive on Zenodo.

A published Zenodo record cannot be deleted. The script therefore works in explicit steps:

  python3 scripts/publish_kk_to_zenodo.py --dry-run            build the archive, verify every file, contact nothing
  python3 scripts/publish_kk_to_zenodo.py --draft              create a draft, upload, set metadata; print the draft id
  python3 scripts/publish_kk_to_zenodo.py --publish DRAFT_ID   publish that draft (irreversible)
  python3 scripts/publish_kk_to_zenodo.py --discard DRAFT_ID   delete an unpublished draft

It refuses to build the archive unless: the paper's generated fragments match the certificates, the working tree has no
uncommitted change to any deposited file, and the three certificates carry positive control flags.

Token: environment ZENODO_TOKEN, else ~/.zenodo_token, else ~/.config/zenodo/token (a bare token, or a NAME=token line).
Add --sandbox to use sandbox.zenodo.org.

Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: --dry-run | Reviewed-by: N
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PAPER = "stream2_k3xk3_flux_census_narain_2026_11_29"
META = REPO / "papers" / "zenodo" / "kk_2026_11_29.zenodo.json"
BUILD = REPO / "papers" / "zenodo" / "build"
ARCHIVE_NAME = "k3xk3_flux_census_narain_reproducibility_2026_11_29.zip"

ARCHIVE_FILES = [
    f"papers/{PAPER}.tex", f"papers/{PAPER}.pdf",
    "papers/tables/kk_facts.tex", "papers/tables/kk_selected.tex", "papers/tables/kk_decompositions.tex",
    "papers/tables/kk_dual_scale.tex",
    "checkers/check_KK1_k3xk3_flux_census.py", "checkers/test_KK1_k3xk3_flux_census_controls.py",
    "checkers/check_KK2_kummer_product_decompositions.py", "checkers/test_KK2_kummer_product_decompositions_controls.py",
    "checkers/check_KK3_heterotic_narain_dual_scale.py", "checkers/test_KK3_heterotic_narain_dual_scale_controls.py",
    "data/certificates/KK1_K3xK3_FLUX_CENSUS.json", "data/certificates/KK2_KUMMER_PRODUCT_DECOMPOSITIONS.json",
    "data/certificates/KK3_HETEROTIC_NARAIN_DUAL_SCALE.json", "data/certificates/C6_SELECTED_CANDIDATE.json",
    "refs/k3xk3_flux_tables_ak_bkw.json",
    "scripts/render_kk_paper.py", "scripts/publish_kk_to_zenodo.py", "papers/zenodo/kk_2026_11_29.zenodo.json",
    "briefs/T0_DECISIONS_2026_11_29_STREAM2_DELEGATED.md", "briefs/WP_KK1_OPENING_2026_11_29.md",
    "briefs/WP_KK2_KUMMER_PRODUCT_DECOMPOSITIONS_2026_11_29.md", "briefs/WP_KK3_HETEROTIC_NARAIN_DUAL_SCALE_2026_11_29.md",
    "briefs/LITERATURE_REVIEW_K3xK3_PRODUCTS_AND_KAEHLER_SIDE_2026_11_29.md",
    "briefs/R2_HETEROTIC_THRESHOLD_INVESTIGATION_2026_11_29.md", "briefs/STREAM2_TO_ALL_STREAMS_RESTART_RESULTS_2026_11_29.md",
    "LICENSE",
]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, check=True).stdout.strip()


def preflight():
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "render_kk_paper.py"), "--check"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("the paper's fragments are stale against the certificates: " + r.stderr.strip())
    for f in ARCHIVE_FILES:
        if not (REPO / f).exists():
            raise SystemExit(f"missing: {f}")
    dirty = git("status", "--porcelain", "--", *ARCHIVE_FILES)
    if dirty:
        raise SystemExit("uncommitted changes in deposited files:\n" + dirty)
    k1 = json.loads((REPO / "data/certificates/KK1_K3xK3_FLUX_CENSUS.json").read_text())["result"]
    k2 = json.loads((REPO / "data/certificates/KK2_KUMMER_PRODUCT_DECOMPOSITIONS.json").read_text())["result"]
    k3 = json.loads((REPO / "data/certificates/KK3_HETEROTIC_NARAIN_DUAL_SCALE.json").read_text())["result"]
    if not (k1["control_AK_table1_reproduced"] and k1["control_BKW_table2_reproduced"] and k2["control_AK_example_reproduced"]
            and k2["all_isomorphisms_exhibited"] and k3["classes_saturating_the_bound"] == [[1, 0, 1]]):
        raise SystemExit("a certificate does not carry the expected positive controls")
    return git("rev-parse", "HEAD"), git("rev-parse", "--abbrev-ref", "HEAD")


def build_archive():
    commit, branch = preflight()
    BUILD.mkdir(parents=True, exist_ok=True)
    manifest = ["# MANIFEST -- K3xK3 flux census / CM products / heterotic Narain dual-scale (2026-11-29)", "",
                f"git commit: {commit}", f"git branch: {branch}",
                "repository: https://github.com/xaviercallens/SocrateAI-Scientific-Agora-K3-DarkMatter", "",
                "To re-run (Python 3 only): python3 checkers/check_KK1_k3xk3_flux_census.py ; the two other checkers ; each",
                "checkers/test_KK*_controls.py. The checkers read data/certificates/C6_SELECTED_CANDIDATE.json and refs/.", "",
                "| sha256 | file |", "|---|---|"]
    manifest += [f"| {sha(REPO / f)} | {f} |" for f in ARCHIVE_FILES]
    mtext = "\n".join(manifest) + "\n"
    out = BUILD / ARCHIVE_NAME
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        info = zipfile.ZipInfo("MANIFEST.md", date_time=(2026, 11, 29, 0, 0, 0))
        z.writestr(info, mtext)
        for f in ARCHIVE_FILES:
            info = zipfile.ZipInfo(f, date_time=(2026, 11, 29, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, (REPO / f).read_bytes())
    (BUILD / "MANIFEST.md").write_text(mtext)
    uploads = [REPO / "papers" / f"{PAPER}.pdf", out, BUILD / "MANIFEST.md"]
    return commit, uploads


def token():
    t = os.environ.get("ZENODO_TOKEN")
    if not t:
        for p in ("~/.zenodo_token", "~/.config/zenodo/token"):
            p = Path(os.path.expanduser(p))
            if p.exists():
                t = p.read_text().strip()
                break
    if not t:
        raise SystemExit("no Zenodo token found")
    t = t.strip().splitlines()[0]
    if "=" in t:
        t = t.split("=", 1)[1]
    return t.strip().strip('"').strip("'")


def request(url, method="GET", data=None, headers=None, tok=None):
    h = {"Accept": "application/json", "User-Agent": "zenodo-deposit-script/1.0"}
    if tok:
        h["Authorization"] = f"Bearer {tok}"
    if headers:
        h.update(headers)
    body = None
    if data is not None:
        if isinstance(data, (dict, list)):
            body, h["Content-Type"] = json.dumps(data).encode(), "application/json"
        else:
            body = data
    req = urllib.request.Request(url, data=body, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            raw = resp.read()
            return (json.loads(raw.decode()) if raw and "json" in resp.headers.get("Content-Type", "") else raw), resp.status
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code} on {method} {url}: {e.read().decode(errors='replace')[:500]}")


def main(argv=None):
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--draft", action="store_true")
    g.add_argument("--publish", type=int, metavar="DRAFT_ID")
    g.add_argument("--discard", type=int, metavar="DRAFT_ID")
    ap.add_argument("--sandbox", action="store_true")
    a = ap.parse_args(argv)
    base = "https://sandbox.zenodo.org/api" if a.sandbox else "https://zenodo.org/api"

    if a.publish is not None:
        res, _ = request(f"{base}/deposit/depositions/{a.publish}/actions/publish", "POST", {}, tok=token())
        print("PUBLISHED record", res.get("record_id"), "DOI", res.get("doi"), "concept DOI", res.get("conceptdoi"))
        print("URL", res.get("links", {}).get("record_html") or res.get("links", {}).get("html"))
        return 0
    if a.discard is not None:
        request(f"{base}/deposit/depositions/{a.discard}", "DELETE", tok=token())
        print("discarded draft", a.discard)
        return 0

    commit, uploads = build_archive()
    meta = json.loads(META.read_text())
    print("commit:", commit)
    for u in uploads:
        print(f"  {u.name:70s} {u.stat().st_size / 1024:9.1f} KB  sha256 {sha(u)[:16]}...")
    print("title:", meta["title"])
    if a.dry_run:
        print("dry run complete: archive built and verified; nothing was contacted")
        return 0
    tok = token()
    dep, _ = request(f"{base}/deposit/depositions", "POST", {}, tok=tok)
    dep_id, bucket = dep["id"], dep["links"]["bucket"]
    for u in uploads:
        request(f"{bucket}/{u.name}", "PUT", u.read_bytes(), {"Content-Type": "application/octet-stream"}, tok)
        print("uploaded", u.name)
    request(f"{base}/deposit/depositions/{dep_id}", "PUT", {"metadata": meta}, tok=tok)
    print("DRAFT", dep_id, "ready:", dep["links"].get("html"))
    print("reserved DOI:", (dep.get("metadata", {}).get("prereserve_doi") or {}).get("doi"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
