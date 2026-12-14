# Attribution

Derived from the installed Playwright CLI skill and references from
[Microsoft Playwright CLI](https://github.com/microsoft/playwright-cli).
The original installed source revision is unknown. The December 14 review
compared `@playwright/cli` 0.1.26 with [Microsoft's tagged release](https://github.com/microsoft/playwright-cli/tree/9d4d8e9a9070b2cb3438e64477b2f2674f52bce0/skills/playwright-cli)
at commit `9d4d8e9a9070b2cb3438e64477b2f2674f52bce0`. The [Apache-2.0
notice](LICENSE.txt) is preserved with normalized line endings.

Local maintenance preserves existing references, moves the command catalog to a
conditional reference, and adds session ownership, secret-artifact handling,
untrusted-page boundaries, explicit dependency handling, and test-spec integrity.
These modified files retain Apache-2.0 licensing. New repository documentation
outside this bundle uses the repository MIT license.

This adaptation scopes browser attachment, storage, route cleanup and
artifacts to the authorized task. It omits automatic publication workflows.
