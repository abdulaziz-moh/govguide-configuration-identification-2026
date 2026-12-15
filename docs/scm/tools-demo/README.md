# GovGuide SCM Tool Identification and Demonstration

**Group 1, Addis Ababa Science and Technology University**

15 December 2026

[Read the group report (PDF)](govguide-scm-tools-report.pdf) or [download the narrated demonstration (MP4, 2 min 09 sec)](https://raw.githubusercontent.com/abdulaziz-moh/govguide-configuration-identification-2026/89077fbb5122ddbf3a05342667b5f7ad5434c663/docs/scm/tools-demo/govguide-scm-demo.mp4).

The video uses synthetic narration to explain the [recorded output](demo-output.txt) from the [demo script](demo.py). The [editable report](govguide-scm-tools-report.docx) is included.

## What to look for

| Video | Activity | GovGuide evidence |
| --- | --- | --- |
| 0:00 | Planning | The [SCM plan](../govguide-scmp.pdf) and [inventory](../ci-inventory.json) identify responsible roles and controlled versions. |
| 0:23 | Identification | The candidate tag identifies one commit. The older login screen and planned sign-in flow have different IDs. |
| 0:42 | Control | [Login PR #1](https://github.com/abdulaziz-moh/govguide-configuration-identification-2026/pull/1) and [catalogue PR #2](https://github.com/abdulaziz-moh/govguide-configuration-identification-2026/pull/2) record two merges. |
| 1:03 | Status accounting | The two files contain six acceptance cases. Browser results are pending. |
| 1:26 | Auditing | An edit to a temporary copy of README.md fails the hash check. Restoring the file makes the check pass again. |
| 1:46 | Release management | Git packages all 37 tracked files at the candidate tag. Formal BL1 approval and the prototype release are pending. |

## Run the demonstration

Use Git and Python 3.9 or later. A full clone includes the history and tag needed for this comparison. If you already have a current clone, run only the last command from its root.

~~~sh
git clone https://github.com/abdulaziz-moh/govguide-configuration-identification-2026.git
cd govguide-configuration-identification-2026
python docs/scm/tools-demo/demo.py --online
~~~

Omit `--online` to work offline. The script compares `BL1-candidate-20261112-r3` with merge `07abc69`. Only the online mode checks the GitHub pull request records. Both modes extract the candidate into a temporary directory, check it, demonstrate the effect of one edit, restore the original bytes and verify the archive file list.

The checker covers 39 inventory items, including 19 with files and 20 planned. The manifest lists 36 files and is itself the 37th file. ZIP compression can vary between Git versions. Compare the file hashes inside the archive when checking another build.
