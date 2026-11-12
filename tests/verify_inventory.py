"""Check the inventory and byte identity of the identification snapshot."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "docs/scm/baselines/BL1-candidate-files.sha256"
RESULTS = "docs/scm/verification/identification-check.json"


def local_file(location):
    path = PurePosixPath(location)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError("Unsafe repository path " + location)
    return ROOT.joinpath(*path.parts)


def verify(*, recording=False):
    inventory = json.loads((ROOT / "docs/scm/ci-inventory.json").read_text(encoding="utf-8"))
    items = inventory["items"]
    ids = [item["ci_id"] for item in items]
    assert len(ids) == len(set(ids)), "Duplicate CI ID"
    assert all(re.fullmatch(r"GG-[A-Z]{3}-\d{3}", value) for value in ids)
    actual = [item for item in items if item["included_in_snapshot"]]
    categories = {item["category"] for item in actual}
    required = {"Reqs", "Design", "Source", "Data", "Test", "Config", "User"}
    assert required <= categories, "Missing required category"
    files = set()
    for item in items:
        for field in ("name", "version", "owner_role", "category", "status"):
            assert item[field], (item["ci_id"], field)
        for location in item["locations"]:
            path = local_file(location)
            if item["included_in_snapshot"]:
                if recording and location == RESULTS:
                    continue
                assert path.is_file(), "Missing CI file " + location
                assert location not in files, "File belongs to two CIs " + location
                files.add(location)
            else:
                assert item["status"] == "Planned"
                assert not path.exists(), "Planned path already exists " + location
    provenance = json.loads((ROOT / "docs/scm/provenance.json").read_text(encoding="utf-8"))
    for entry in provenance["sources"]:
        assert sha256(local_file(entry["location"]).read_bytes()).hexdigest() == entry["sha256"], entry["location"]

    manifest = local_file(MANIFEST)
    manifest_files = None
    if manifest.exists():
        expected = {}
        for line in manifest.read_text(encoding="utf-8").splitlines():
            digest, location = line.split("  ", 1)
            assert re.fullmatch("[0-9a-f]{64}", digest)
            assert location not in expected
            expected[location] = digest
            assert sha256(local_file(location).read_bytes()).hexdigest() == digest, location
        present = {
            path.relative_to(ROOT).as_posix()
            for path in ROOT.rglob("*")
            if path.is_file() and ".git" not in path.relative_to(ROOT).parts
        }
        assert present == set(expected) | {MANIFEST}, "Manifest membership differs from repository"
        manifest_files = len(expected)
    return {
        "date_utc": datetime.now(timezone.utc).isoformat(),
        "result": "PASS", "ci_count": len(items), "actual_ci_count": len(actual),
        "planned_ci_count": len(items) - len(actual), "identified_file_count": len(files),
        "source_hashes_checked": len(provenance["sources"]),
        "required_categories": sorted(required), "manifest_file_count": manifest_files,
        "scope": "Identification, paths, category coverage, source hashes, and manifest when present.",
        "functional_tests": "Pending prototype verification.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    if args.record and local_file(MANIFEST).exists():
        parser.error("The snapshot is frozen. Create a new reviewed snapshot before recording new results.")
    result = verify(recording=args.record)
    if args.record:
        destination = local_file(RESULTS)
        destination.parent.mkdir(parents=True, exist_ok=True)
        result["manifest_note"] = "The final manifest check is recorded in the submission baseline receipt."
        destination.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        verify()
    print(json.dumps(result, indent=2))
