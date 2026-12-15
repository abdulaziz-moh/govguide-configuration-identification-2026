"""Reproduce the GovGuide SCM demonstration. Use Python 3.9+ and a full Git clone."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[3]
TAG = "BL1-candidate-20261112-r3"
BASE = "f67d5550dee3c18f56cec6332f93b2cc8aa812ce"
END = "07abc690f05582d2f84ee7a9622f1b4f29df8891"
API = "https://api.github.com/repos/abdulaziz-moh/govguide-configuration-identification-2026"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def audit(folder):
    return subprocess.run([sys.executable, "-I", "tests/verify_inventory.py"],
                          cwd=folder, text=True, capture_output=True)


def demo(online):
    print("1. Planning")
    data = json.loads(git("show", BASE + ":docs/scm/ci-inventory.json"))
    by_id = {row["ci_id"]: row for row in data["items"]}
    for key in ("GG-DOC-001", "GG-DOC-002", "GG-TST-002"):
        row = by_id[key]
        print(key, row["name"], "v" + row["version"], "/", row["owner_role"])
    print("\n2. Identification")
    print("$ git rev-list -n 1", TAG)
    commit = git("rev-list", "-n", "1", TAG).decode().strip()
    print(commit)
    check(commit == BASE and data["snapshot_tag"] == TAG, "Unexpected tag")
    for key in ("GG-SRC-101", "GG-SRC-001", "GG-SRC-002", "GG-TST-001"):
        row = by_id[key]
        print(key, row["status"].ljust(10), row["name"])
    print("\n3. Change control")
    print("$ git log --merges --oneline f67d555..07abc69")
    print(git("log", "--merges", "--oneline", BASE + ".." + END).decode().strip())
    for number, name, merge in [(1, "login", "8dc0390"), (2, "service-catalog", "07abc69")]:
        if online:
            with urlopen(API + "/pulls/" + str(number), timeout=15) as response:
                pr = json.load(response)
            check(pr["merged"] and pr["merge_commit_sha"].startswith(merge)
                  and pr["head"]["ref"] == "feature/" + name and pr["base"]["ref"] == "main",
                  "Unexpected pull request record")
            print(f"GitHub PR #{number}   feature/{name} -> main   merged {merge}")
    print("\n4. Status accounting")
    print("$ git diff --name-status f67d555 07abc69")
    changes = git("diff", "--name-status", BASE, END).decode().splitlines()
    check(len(changes) == 2, "Expected two added files")
    for line in changes:
        status, path = line.split("\t")
        check(status == "A" and path.startswith("tests/acceptance-criteria/"), line)
        print(status, path)
        rows = git("show", END + ":" + path).decode().splitlines()
        cases = [r.split("|")[1].strip() for r in rows if r.startswith(("| LOGIN-", "| CAT-"))]
        check(len(cases) == 3, path)
        print("  Cases:", ", ".join(cases))
        if "CAT-03" in cases:
            print("CAT-03 expects:", next(r for r in rows if r.startswith("| CAT-03")).split("|")[3].strip())
    print("Six cases defined. Browser execution pending.")
    print("\n5. Configuration audit")
    archive = git("archive", "--format=zip", TAG)
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        with ZipFile(BytesIO(archive)) as z:
            z.extractall(folder)
        print("$ python -I tests/verify_inventory.py  (in the extracted tag)")
        result = audit(folder)
        check(result.returncode == 0, result.stderr)
        info = json.loads(result.stdout)
        print(info["result"], "/", info["ci_count"], "items /", info["actual_ci_count"],
              "included /", info["planned_ci_count"], "planned")
        print(info["source_hashes_checked"], "source hashes /", info["manifest_file_count"],
              "manifest entries /", len(info["required_categories"]), "required categories")
        readme = folder / "README.md"
        original = readme.read_bytes()
        readme.write_bytes(original + b"\nTemporary audit example\n")
        changed = audit(folder)
        check(changed.returncode != 0 and "AssertionError: README.md" in changed.stderr,
              "Unexpected audit result after the edit")
        print("Changed temporary README.md ->", changed.stderr.strip().splitlines()[-1])
        readme.write_bytes(original)
        restored = audit(folder)
        check(restored.returncode == 0, restored.stderr)
        print("Restored original README.md ->", json.loads(restored.stdout)["result"])
        print("\n6. Release management")
        print("$ git archive --format=zip", TAG)
        files = [n for n in z.namelist() if not n.endswith("/")]
        tracked = git("ls-tree", "-r", "--name-only", BASE).decode().splitlines()
        check(sorted(files) == sorted(tracked), "Archive file list differs")
        print("ZIP contents match all", len(files), "tracked files.")
        print("Manifest SHA-256:")
        print(sha256((folder / "docs/scm/baselines/BL1-candidate-files.sha256").read_bytes()).hexdigest())
        print("Archive SHA-256 for this run:")
        print(sha256(archive).hexdigest())
        print("Candidate verified. BL1 approval and prototype release remain pending.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="Also verify both public GitHub pull requests.")
    demo(parser.parse_args().online)
