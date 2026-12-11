"""Controls for refs/MANIFEST.md: every hash-pinned row matches its file (Gate D).

Added 2026-12-11 after a drift was found. The row for
lean_attestations_rankjump_2026_09_27.json kept the hash of the file as written by 8b3e7fb
(2026-09-27) for about 2.5 months after 69efc21 (2026-09-29) rewrote the file. Before this
file, nothing checked the manifest's hashes: the drift was found by a one-off script.

What is checked
- Every manifest row `| <file> | <64-hex sha256> | ...` names a file that exists in refs/,
  and the file's sha256 equals the row's (positive control, on the real manifest).
- The parser is not vacuous: it must find at least MIN_PINNED_ROWS hash-pinned rows.
- The manifest's header says every file in refs/ must be listed. Five files were not listed
  on 2026-12-11; the first pass froze them in a ratchet (KNOWN_UNLISTED_2026_12_11). The
  second pass the same day listed all five, with sources checked that day, and emptied the
  ratchet. Any unlisted file now fails. The ratchet mechanism stays: a known entry that
  gets listed or removed must be dropped from the set, or the check fails.
- Negative controls, each of which must make the check fail: a wrong hash, a row naming a
  missing file, a new unlisted file, a stale ratchet entry, a duplicated row, and the exact
  2026-12-11 drift (the real manifest with the old hash put back).

Ce que ce module ne prouve pas
- That a row's source / citation text is accurate or current. The 2026-12-11 row also had a
  stale description; no script can see that.
- Anything about rows whose second column is not a 64-hex hash (recurrences_v1.json is
  tracked by per-checker refs_sha256 fields, as its row says).
- That certificates pin the same hash as the manifest.
- That the five rows listed on 2026-12-11 are right about their sources. Their sha256 is
  checked here; their source text was checked once, by hand, against the public OEIS
  entries and files re-downloaded that day, and against git history.

Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11 | Verified-by: pytest, controls below
(producer = verifier) | Reviewed-by: T0 N (correction authorised by the owner, 2026-12-11)
"""

import hashlib
import re
import shutil
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
REFS = REPO / "refs"
MANIFEST = REFS / "MANIFEST.md"

MIN_PINNED_ROWS = 14  # hash-pinned rows after the five files were listed, 2026-12-11 (was 9)
# Emptied on 2026-12-11 (second pass): literature_provenance.txt, oeis_A002652_bfile.txt,
# oeis_A279618_bfile.txt, oeis_A279619_bfile.txt and simulator_k3t2_ledger_counts_v3.json now
# have rows. Kept as an empty ratchet so the name used by the controls below stays valid.
KNOWN_UNLISTED_2026_12_11 = frozenset()

DRIFT_FILE = "lean_attestations_rankjump_2026_09_27.json"
DRIFT_OLD = "8bf825ac87c2ef31f88194b1a11c2e3ac28326a2a6fad10850e7c1701778f95f"
DRIFT_NEW = "6bf0f7b56f764d5acef672a625e952e49f4c1f4c7ef49e35ca78aefe2e82f0c8"

_ROW = re.compile(r"^\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|")
_HEX64 = re.compile(r"[0-9a-f]{64}")


def parse_manifest(text):
    """Return (pinned, listed): {file: sha256} for hash-pinned rows, and every listed file."""
    pinned, listed = {}, set()
    for line in text.splitlines():
        m = _ROW.match(line)
        if not m:
            continue
        name, second = m.group(1), m.group(2)
        if name == "file" or set(name) <= set("-: "):
            continue  # table header or separator
        listed.add(name)
        if _HEX64.fullmatch(second):
            if name in pinned:
                raise ValueError(f"duplicate hash-pinned row: {name}")
            pinned[name] = second
    return pinned, listed


def check(manifest_text, refs_dir, known_unlisted):
    """Return (pinned, errors). errors is empty iff the manifest and refs_dir agree."""
    errors = []
    try:
        pinned, listed = parse_manifest(manifest_text)
    except ValueError as exc:
        return {}, [str(exc)]
    for name, want in sorted(pinned.items()):
        path = refs_dir / name
        if not path.is_file():
            errors.append(f"missing file: {name}")
            continue
        got = hashlib.sha256(path.read_bytes()).hexdigest()
        if got != want:
            errors.append(f"hash mismatch: {name}: manifest {want[:16]}..., file {got[:16]}...")
    present = {p.name for p in refs_dir.iterdir() if p.is_file() and p.name != "MANIFEST.md"}
    unlisted = present - listed
    for name in sorted(unlisted - known_unlisted):
        errors.append(f"unlisted file: {name}")
    for name in sorted(known_unlisted - unlisted):
        errors.append(f"stale KNOWN_UNLISTED entry: {name} (now listed or removed; drop it)")
    return pinned, errors


def _real():
    return MANIFEST.read_text(encoding="utf-8")


# ---------------------------------------------------------------- positive controls


def test_real_manifest_hashes_match():
    pinned, errors = check(_real(), REFS, KNOWN_UNLISTED_2026_12_11)
    assert errors == [], errors
    assert len(pinned) >= MIN_PINNED_ROWS, f"parser found only {len(pinned)} pinned rows"


def test_corrected_row_is_pinned_to_current_hash():
    pinned, _ = parse_manifest(_real())
    assert pinned[DRIFT_FILE] == DRIFT_NEW


# ---------------------------------------------------------------- negative controls


@pytest.fixture
def tiny(tmp_path):
    refs = tmp_path / "refs"
    refs.mkdir()
    (refs / "a.json").write_bytes(b'{"a": 1}\n')
    good = hashlib.sha256(b'{"a": 1}\n').hexdigest()
    head = "| file | sha256 | source / citation | added |\n|---|---|---|---|\n"
    return refs, head, good


def test_tiny_good_manifest_passes(tiny):
    refs, head, good = tiny
    pinned, errors = check(head + f"| a.json | {good} | x | d |\n", refs, frozenset())
    assert errors == [] and pinned == {"a.json": good}


def test_negative_wrong_hash(tiny):
    refs, head, good = tiny
    bad = ("0" if good[0] != "0" else "1") + good[1:]
    _, errors = check(head + f"| a.json | {bad} | x | d |\n", refs, frozenset())
    assert any(e.startswith("hash mismatch: a.json") for e in errors), errors


def test_negative_missing_file(tiny):
    refs, head, good = tiny
    text = head + f"| a.json | {good} | x | d |\n| b.json | {good} | x | d |\n"
    _, errors = check(text, refs, frozenset())
    assert "missing file: b.json" in errors, errors


def test_negative_new_unlisted_file(tiny):
    refs, head, good = tiny
    (refs / "c.txt").write_text("new\n")
    _, errors = check(head + f"| a.json | {good} | x | d |\n", refs, frozenset())
    assert "unlisted file: c.txt" in errors, errors


def test_negative_stale_ratchet_entry(tiny):
    refs, head, good = tiny
    _, errors = check(head + f"| a.json | {good} | x | d |\n", refs, frozenset({"gone.txt"}))
    assert any(e.startswith("stale KNOWN_UNLISTED entry: gone.txt") for e in errors), errors


def test_negative_duplicate_row(tiny):
    refs, head, good = tiny
    text = head + f"| a.json | {good} | x | d |\n" * 2
    _, errors = check(text, refs, frozenset())
    assert any(e.startswith("duplicate hash-pinned row: a.json") for e in errors), errors


def test_negative_the_2026_12_11_drift_is_caught(tmp_path):
    """The real manifest with the pre-correction hash put back must fail on that row only."""
    text = _real()
    assert text.count(DRIFT_NEW) >= 1
    row = [l for l in text.splitlines() if l.startswith(f"| {DRIFT_FILE} |")]
    assert len(row) == 1
    reverted = text.replace(row[0], row[0].replace(DRIFT_NEW, DRIFT_OLD, 1))
    _, errors = check(reverted, REFS, KNOWN_UNLISTED_2026_12_11)
    assert errors == [f"hash mismatch: {DRIFT_FILE}: manifest {DRIFT_OLD[:16]}..., file {DRIFT_NEW[:16]}..."], errors
