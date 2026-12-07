# GovGuide service catalogue acceptance checks

Scope: listing government services and opening their guides in the web prototype. See the [SCMP](../../docs/scm/govguide-scmp.pdf) for scope and the [CI inventory](../../docs/scm/ci-inventory.json) for GG-SRC-002, the catalogue, and GG-TST-001, the browser tests.

Open the service list using a sample account. Use sample data with at least two distinct services and a guide with known steps and required documents. Record the commit tested, browser, test date, and actual result for each case.

| Case | Steps | Expected result |
| --- | --- | --- |
| CAT-01 | Open the service list. | The list shows the names of the services in the sample data. |
| CAT-02 | Search using part of a known service name. Then search for a term absent from the sample data. | The first search returns the matching service. The second shows an empty results message. |
| CAT-03 | Open a service from the list. Compare the guide with the sample data. | The guide shows the selected service's title, steps, and required documents. |

Run these cases after the catalogue and sample data are available. Record results separately after execution.
