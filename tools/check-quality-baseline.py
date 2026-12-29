#!/usr/bin/env python3
"""Prüft einen Kandidaten ausschließlich mit dem freigegebenen Git-Basisstand."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "quality-baseline.json"
FIXED = {MANIFEST, "AGENTS.md", "how-to-web.lock.json", "how-to-web.config.json"}
PREFIXES = ("tools/", ".github/")
APP = ("index.html", "stadtteilfest.html", "en/index.html",
       "en/stadtteilfest.html", "script.js", "styles.css")


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def tree(ref):
    result = {}
    for entry in git("ls-tree", "-r", "-z", ref).split(b"\0"):
        if entry:
            meta, path = entry.split(b"\t", 1)
            mode, kind, oid = meta.decode("ascii").split()
            result[path.decode("utf-8")] = (mode, kind, oid)
    return result


def blob(entry):
    mode, kind, oid = entry
    if mode not in ("100644", "100755") or kind != "blob":
        raise ValueError("Keine reguläre Datei in der Prüfbasis oder Anwendung")
    return git("cat-file", "blob", oid)


def protected(path):
    return path in FIXED or path.startswith(PREFIXES)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="Freigegebener Basis-Commit")
    parser.add_argument("--head", required=True, help="Zu prüfender Commit")
    args = parser.parse_args()
    base, head = [git("rev-parse", "--verify", ref + "^{commit}").decode().strip()
                  for ref in (args.base, args.head)]
    a, b = tree(base), tree(head)
    manifest = json.loads(blob(a[MANIFEST]))
    expected = manifest["sha256"]
    paths = {p for p in a if protected(p)} - {MANIFEST}
    if set(expected) != paths:
        raise ValueError("Unvollständige Hash-Liste der freigegebenen Basis")
    for p in sorted(paths):
        if hashlib.sha256(blob(a[p])).hexdigest() != expected[p]:
            raise ValueError(f"Hash der freigegebenen Basis stimmt nicht: {p}")
    changed = {p for p in a.keys() | b.keys() if a.get(p) != b.get(p)}
    guarded = sorted(p for p in changed if protected(p))
    if guarded:
        print("QUALITY_BASELINE_CHANGE: gesonderte Freigabe erforderlich", flush=True)
        for p in guarded:
            print(f"  {ascii(p)}", flush=True)
        if changed - set(guarded):
            print("Prüfbasis und andere Änderungen müssen getrennt werden.", flush=True)
        return 1
    # Keine Skripte oder Abhängigkeiten aus dem Kandidaten ausführen.
    with tempfile.TemporaryDirectory(prefix="portfolio-check-") as directory:
        folder = Path(directory)
        for p in APP:
            destination = folder / p
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(blob(b[p]))
        checker = folder / "tools/check-portfolio.py"
        checker.parent.mkdir()
        checker.write_bytes(blob(a["tools/check-portfolio.py"]))
        subprocess.run([sys.executable, "-I", str(checker)], cwd=folder, check=True)
    print(f"QUALITY_BASELINE_OK base={base} head={head}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        print(f"QUALITY_BASELINE_FAIL: {error}", file=sys.stderr)
        sys.exit(1)
