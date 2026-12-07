# GovGuide login acceptance checks

Scope: the web prototype's sign-in page and the signed-in service list. See the [SCMP](../../docs/scm/govguide-scmp.pdf) for the prototype scope and the [CI inventory](../../docs/scm/ci-inventory.json) for GG-SRC-001, the sign-in flow, and GG-TST-001, the browser tests.

Use a sample account and start in a fresh browser session. Record the commit tested, browser, test date, and actual result for each case.

| Case | Steps | Expected result |
| --- | --- | --- |
| LOGIN-01 | Open the login page. Submit the sample account's valid credentials. | The session starts and the service list opens. |
| LOGIN-02 | Open the login page in a fresh session. Submit the sample account name with an incorrect password. | The page shows a clear error and no session starts. |
| LOGIN-03 | Leave the password empty and submit the form. | The form asks for the missing password and no session starts. |

These cases are ready to run when a working prototype and a sample account are available. Record results separately after execution.
