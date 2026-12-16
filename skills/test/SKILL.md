---
name: test
description: Write or trim tests for a file, function or the recent changes by the testing rules. Use to add tests for a change, cover a regression, or cut low-value tests.
argument-hint: "[file | function | diff range] [trim | regression for #n]"
context: fork
---

# Test

Write the fewest tests that pin a change's behavior, and delete the ones that no longer earn their place.

**Target:** the user's argument (a file, a function or a diff range, with any instruction). Without one, the
uncommitted changes, else the last commit.

1. Call the Skill tool with `testing` and apply every rule in it, plus the project's own testing rules. The project's
   win.
2. Read the target and the spec section or task it implements.
3. List the behaviors that earn a test, each with its reason. Everything else is checked by reading.
4. Read the existing tests for the target. Extend, parametrize or delete them before adding files; reuse the project's
   fixtures and fakes, framework and naming.
5. Write the tests through the public entry point and run them. Check that each new test fails when its behavior is
   broken. Report, never hide, a failure that reveals a bug in the code.
6. Report each test added, changed or deleted with its reason, and what you left to review and why.
