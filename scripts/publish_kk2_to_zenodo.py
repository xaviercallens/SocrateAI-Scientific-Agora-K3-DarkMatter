#!/usr/bin/env python3
"""publish_kk2_to_zenodo.py -- deposit VERSION 2 (Parts I and II) of the K3xK3 / Narain report under the existing concept DOI.

Version 1 (record 24651646, concept 24651645) holds WP-KK1..KK3. This script creates a NEW VERSION of that record: Part I with one
corrected sentence, Part II (WP-KK4..KK8), and a reproducibility archive. A published Zenodo record cannot be deleted. The script
therefore works in explicit steps:

  python3 scripts/publish_kk2_to_zenodo.py --dry-run             build the archive, verify every file, contact nothing
  python3 scripts/publish_kk2_to_zenodo.py --draft               new-version draft of record 24651646: replace the files, set metadata
  python3 scripts/publish_kk2_to_zenodo.py --inspect DRAFT_ID    print the draft's metadata and files as Zenodo holds them
  python3 scripts/publish_kk2_to_zenodo.py --publish DRAFT_ID    publish that draft (irreversible)
  python3 scripts/publish_kk2_to_zenodo.py --discard DRAFT_ID    delete an unpublished draft

It refuses to build the archive unless: both papers' generated fragments match the certificates, the working tree has no uncommitted
change to any deposited file, the commit is on origin, and the certificates carry positive verdicts.

Token: environment ZENODO_TOKEN, else ~/.zenodo_token, else ~/.config/zenodo/token (a bare token, or a NAME=token line).
Add --sandbox to use sandbox.zenodo.org (the parent record id then has to be given with --parent).

Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-11-30 | Verified-by: --dry-run | Reviewed-by: N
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
PAPER1 = "stream2_k3xk3_flux_census_narain_2026_11_29"
PAPER2 = "stream2_k3xk3_narain_frames_range_2026_11_30"
META = REPO / "papers" / "zenodo" / "kk_2026_11_30_v2.zenodo.json"
BUILD = REPO / "papers" / "zenodo" / "build_v2"
ARCHIVE_NAME = "k3xk3_narain_reproducibility_v2_2026_11_30.zip"
PARENT_RECORD = 24651646          # version 1, the latest published version of concept 24651645

ARCHIVE_FILES = [
    f"papers/{PAPER1}.tex", f"papers/{PAPER1}.pdf", f"papers/{PAPER2}.tex", f"papers/{PAPER2}.pdf",
    "papers/tables/kk_facts.tex", "papers/tables/kk_selected.tex", "papers/tables/kk_decompositions.tex", "papers/tables/kk_dual_scale.tex",
    "papers/tables/kk2_facts.tex", "papers/tables/kk2_frames.tex", "papers/tables/kk2_minima.tex", "papers/tables/kk2_family.tex",
    *[f"checkers/check_{n}.py" for n in ("KK1_k3xk3_flux_census", "KK2_kummer_product_decompositions",
                                         "KK3_heterotic_narain_dual_scale", "KK4_narain_points_of_a_lattice",
                                         "KK5_dual_scale_range_scan", "KK6_s2_theorem", "KK7_orientifold_frame_lattice",
                                         "KK8_intrinsic_minimum_bounds")],
    *[f"checkers/test_{n}_controls.py" for n in ("KK1_k3xk3_flux_census", "KK2_kummer_product_decompositions",
                                                 "KK3_heterotic_narain_dual_scale", "KK4_narain_points_of_a_lattice",
                                                 "KK5_dual_scale_range_scan", "KK6_s2_theorem", "KK7_orientifold_frame_lattice",
                                                 "KK8_intrinsic_minimum_bounds")],
    *[f"data/certificates/{n}.json" for n in ("KK1_K3xK3_FLUX_CENSUS", "KK2_KUMMER_PRODUCT_DECOMPOSITIONS",
                                              "KK3_HETEROTIC_NARAIN_DUAL_SCALE", "KK4_NARAIN_POINTS_OF_A_LATTICE",
                                              "KK5_DUAL_SCALE_RANGE_SCAN", "KK6_S2_THEOREM", "KK7_ORIENTIFOLD_FRAME_LATTICE",
                                              "KK8_INTRINSIC_MINIMUM_BOUNDS", "C6_SELECTED_CANDIDATE")],
    "refs/k3xk3_flux_tables_ak_bkw.json",
    "scripts/render_kk_paper.py", "scripts/render_kk2_paper.py", "scripts/publish_kk_to_zenodo.py", "scripts/publish_kk2_to_zenodo.py",
    "papers/zenodo/kk_2026_11_29.zenodo.json", "papers/zenodo/kk_2026_11_30_v2.zenodo.json",
    "briefs/T0_DECISIONS_2026_11_29_STREAM2_DELEGATED.md", "briefs/WP_KK1_OPENING_2026_11_29.md",
    "briefs/WP_KK2_KUMMER_PRODUCT_DECOMPOSITIONS_2026_11_29.md", "briefs/WP_KK3_HETEROTIC_NARAIN_DUAL_SCALE_2026_11_29.md",
    "briefs/WP_KK4_NARAIN_POINTS_OF_A_LATTICE_2026_11_29.md", "briefs/WP_KK5_DUAL_SCALE_RANGE_SCAN_2026_11_29.md",
    "briefs/WP_KK6_S2_THEOREM_2026_11_29.md", "briefs/WP_KK7_ORIENTIFOLD_FRAME_2026_11_29.md",
    "briefs/WP_KK8_INTRINSIC_MINIMUM_BOUNDS_2026_11_29.md",
    "briefs/LITERATURE_REVIEW_K3xK3_PRODUCTS_AND_KAEHLER_SIDE_2026_11_29.md",
    "briefs/R2_HETEROTIC_THRESHOLD_INVESTIGATION_2026_11_29.md", "briefs/STREAM2_TO_ALL_STREAMS_RESTART_RESULTS_2026_11_29.md",
    "LICENSE",
]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, check=True).stdout.strip()


def preflight():
    for script in ("render_kk_paper.py", "render_kk2_paper.py"):
        r = subprocess.run([sys.executable, str(REPO / "scripts" / script), "--check"], capture_output=True, text=True)
        if r.returncode:
            raise SystemExit(f"{script}: the papers' fragments are stale against the certificates: " + r.stderr.strip())
    for f in ARCHIVE_FILES:
        if not (REPO / f).exists():
            raise SystemExit(f"missing: {f}")
    dirty = git("status", "--porcelain", "--", *ARCHIVE_FILES)
    if dirty:
        raise SystemExit("uncommitted changes in deposited files:\n" + dirty)
    commit = git("rev-parse", "HEAD")
    if not git("branch", "-r", "--contains", commit):
        raise SystemExit("HEAD is not on origin: push first, so that the MANIFEST names a commit anyone can fetch")
    res = {n: json.loads((REPO / f"data/certificates/{n}.json").read_text())["result"]
           for n in ("KK1_K3xK3_FLUX_CENSUS", "KK2_KUMMER_PRODUCT_DECOMPOSITIONS", "KK3_HETEROTIC_NARAIN_DUAL_SCALE")}
    k1, k2, k3 = res["KK1_K3xK3_FLUX_CENSUS"], res["KK2_KUMMER_PRODUCT_DECOMPOSITIONS"], res["KK3_HETEROTIC_NARAIN_DUAL_SCALE"]
    if not (k1["control_AK_table1_reproduced"] and k1["control_BKW_table2_reproduced"] and k2["control_AK_example_reproduced"]
            and k2["all_isomorphisms_exhibited"] and k3["classes_saturating_the_bound"] == [[1, 0, 1]]):
        raise SystemExit("a Part I certificate does not carry the expected positive controls")
    return commit, git("rev-parse", "--abbrev-ref", "HEAD")


def build_archive():
    commit, branch = preflight()
    BUILD.mkdir(parents=True, exist_ok=True)
    manifest = ["# MANIFEST -- K3xK3 flux census, CM products, Narain points of T^2: Parts I and II (version 2, 2026-11-30)", "",
                f"git commit: {commit}", f"git branch: {branch}",
                "repository: https://github.com/xaviercallens/SocrateAI-Scientific-Agora-K3-DarkMatter", "",
                "To re-run (Python 3 only): python3 checkers/check_KK1_k3xk3_flux_census.py ; then the seven other checkers in order",
                "(KK2 ... KK8: later ones import earlier ones) ; each checkers/test_KK*_controls.py. The checkers read",
                "data/certificates/C6_SELECTED_CANDIDATE.json and refs/. Papers: python3 scripts/render_kk_paper.py --check ;",
                "python3 scripts/render_kk2_paper.py --check.", "",
                "| sha256 | file |", "|---|---|"]
    manifest += [f"| {sha(REPO / f)} | {f} |" for f in ARCHIVE_FILES]
    mtext = "\n".join(manifest) + "\n"
    out = BUILD / ARCHIVE_NAME
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        info = zipfile.ZipInfo("MANIFEST.md", date_time=(2026, 11, 30, 0, 0, 0))
        z.writestr(info, mtext)
        for f in ARCHIVE_FILES:
            info = zipfile.ZipInfo(f, date_time=(2026, 11, 30, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, (REPO / f).read_bytes())
    (BUILD / "MANIFEST.md").write_text(mtext)
    uploads = [REPO / "papers" / f"{PAPER1}.pdf", REPO / "papers" / f"{PAPER2}.pdf", out, BUILD / "MANIFEST.md"]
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
        with urllib.request.urlopen(req, timeout=300) as resp:
            raw = resp.read()
            return (json.loads(raw.decode()) if raw and "json" in resp.headers.get("Content-Type", "") else raw), resp.status
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code} on {method} {url}: {e.read().decode(errors='replace')[:600]}")


def main(argv=None):
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--draft", action="store_true")
    g.add_argument("--inspect", type=int, metavar="DRAFT_ID")
    g.add_argument("--publish", type=int, metavar="DRAFT_ID")
    g.add_argument("--discard", type=int, metavar="DRAFT_ID")
    ap.add_argument("--sandbox", action="store_true")
    ap.add_argument("--parent", type=int, default=PARENT_RECORD, help="record id of the version to base the new version on")
    a = ap.parse_args(argv)
    base = "https://sandbox.zenodo.org/api" if a.sandbox else "https://zenodo.org/api"

    if a.inspect is not None:
        d, _ = request(f"{base}/deposit/depositions/{a.inspect}", tok=token())
        m = d.get("metadata", {})
        print("id", d["id"], "| state", d.get("state"), "| submitted", d.get("submitted"), "| concept", d.get("conceptrecid"))
        print("title:", m.get("title"))
        print("version:", m.get("version"), "| license:", m.get("license"), "| access:", m.get("access_right"), "| type:", m.get("upload_type"))
        print("reserved DOI:", (m.get("prereserve_doi") or {}).get("doi"))
        print("keywords:", len(m.get("keywords", [])), "| related:", len(m.get("related_identifiers", [])), "| description chars:", len(m.get("description", "")))
        for f in d.get("files", []):
            print(f"  file {f['filename']:70s} {f['filesize'] / 1024:9.1f} KB  md5 {f.get('checksum')}")
        return 0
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
    print("title:", meta["title"], "| version:", meta["version"])
    if a.dry_run:
        print("dry run complete: archive built and verified; nothing was contacted")
        return 0
    tok = token()
    res, _ = request(f"{base}/deposit/depositions/{a.parent}/actions/newversion", "POST", {}, tok=tok)
    draft_url = res["links"]["latest_draft"]
    dep, _ = request(draft_url, tok=tok)
    dep_id, bucket = dep["id"], dep["links"]["bucket"]
    for old in dep.get("files", []):                      # the new version starts with a copy of the previous files
        request(f"{base}/deposit/depositions/{dep_id}/files/{old['id']}", "DELETE", tok=tok)
        print("removed from the draft (still in version 1):", old["filename"])
    for u in uploads:
        request(f"{bucket}/{u.name}", "PUT", u.read_bytes(), {"Content-Type": "application/octet-stream"}, tok)
        print("uploaded", u.name)
    request(f"{base}/deposit/depositions/{dep_id}", "PUT", {"metadata": meta}, tok=tok)
    dep, _ = request(f"{base}/deposit/depositions/{dep_id}", tok=tok)
    print("DRAFT", dep_id, "ready:", dep["links"].get("html"))
    print("reserved DOI:", (dep.get("metadata", {}).get("prereserve_doi") or {}).get("doi"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
