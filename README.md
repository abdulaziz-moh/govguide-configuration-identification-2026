# GovGuide Configuration Identification

Software Configuration Management Part I. Submission date 12 November 2026.

## SCM Tool Identification and Demonstration

[Group report and video, 15 December 2026](docs/scm/tools-demo/)

Trace the two acceptance-case changes, check a temporary copy of the candidate and verify the archive.

## Part I submission documents

- [CI Inventory](docs/scm/govguide-ci-inventory.pdf)
- [Identification and Naming Rules](docs/scm/govguide-ci-identification-rules.pdf)
- [Initial Baseline Record](docs/scm/baselines/govguide-initial-baseline.pdf)
- [Software Configuration Management Plan](docs/scm/govguide-scmp.pdf)

Each PDF has a matching editable Word document in the same folder.
The machine-readable inventory is [ci-inventory.json](docs/scm/ci-inventory.json).

## What the snapshot contains

The repository contains the submission documents and selected existing GovGuide artifacts.
Reference source files retain their original content and technology. They are partial source snapshots
for identification and review. This package provides evidence of file identity and storage.
The future web-first implementation is recorded as planned in the inventory.

The requirements, design, source, database, test, configuration, and user-documentation categories all
have packaged items. Existing test templates contain skeletons. Functional behavior must be tested
when the working prototype is prepared.

## Find a file

- docs/ contains submission documents, requirements, UI references, and provenance.
- src/ contains selected web and mobile source references.
- tests/ contains the identification checker, checklist, and original test skeletons.
- releases/ reserves the release-record location.

The main owner roles are SCM Coordinator, Developer, QA and Release Lead, and Content and Docs Lead.
Names for the roles must be recorded by the team before approval decisions.

## Reproduce the initial snapshot

The annotated snapshot tag is BL1-candidate-20261112-r3. The intended formally approved baseline is BL1.
Group approval is pending and will be recorded before BL1 is created.

```sh
git clone https://github.com/abdulaziz-moh/govguide-configuration-identification-2026.git
cd govguide-configuration-identification-2026
git checkout BL1-candidate-20261112-r3
python tests/verify_inventory.py
```

The check validates actual inventory paths, source-file hashes, the file manifest, and category coverage.
It does not run the application. The exact tagged commit is recorded in the submission baseline receipt.
Keep the tag fixed. Any correction requires a new reviewed snapshot.

## Source records

Selected web files came from GovGuide commit c95ca7b49f958a3eafe760fe301075e9442bcf0c.
The selected mobile model came from GOVGUIDE_MOBILE commit 7bec5929c28b4ef143c15e9f204e4b3d52920e4b.
The provenance map records the SHA-256 of every imported source file and document.
