---
name: test
description: Generate tests for the specified file, function, or recently changed code - explicit assertions, happy path, error and edge cases, in the project's own test framework.
argument-hint: "[file | function | --unit | --integration | --edge | --coverage]"
---

# Generate Tests

Write tests that catch bugs, not tests that just pass.

**Target:** the user's argument (file path or function name). Without one, test the recently changed code (`git diff HEAD --name-only`, else the last commit). Flags: `--unit`, `--integration`, `--edge` (edge cases only), `--coverage` (run with coverage and fill the largest gaps).

After writing, run the new tests and report results; fix tests that fail because of the test, and report (do not hide) failures that reveal a bug in the code.

## Principles

1. Every test MUST have explicit assertions — "it ran without error" is not a test
2. Test behavior, not implementation details — black-box over white-box
3. Cover happy path, error cases, and edge cases for every feature
4. Use realistic test data — not "test", "foo", "asdf"
5. Tests must be independent — no shared mutable state between tests

## Test Structure

Use the Arrange → Act → Assert pattern, clearly separated:

```
describe [Feature]
  describe [Scenario]
    it should [expected behavior] when [condition]
      # Arrange — set up test data and preconditions
      # Act — call the function or trigger the behavior
      # Assert — verify SPECIFIC outcomes (minimum 3 assertions)
```

## Assertion Rules

- Assert the return value or output exactly (not just "is truthy")
- Assert relevant state changes
- Assert error messages on failure paths — not just that an error was thrown
- Minimum 3 meaningful assertions per test

```
# GOOD — specific assertions
assert result.status == 200
assert result.body["user"]["email"] == "test@example.com"
assert result.body["user"]["id"] is not None

# BAD — too vague
assert result is not None
assert result.ok
```

## Coverage Requirements

For each function or behavior being tested, write:

1. **Happy path** — correct inputs, expected output
2. **Error case** — invalid input or missing resource → correct error returned
3. **Edge case** — empty list, zero value, maximum size, concurrent call

## Language-Agnostic Approach

Detect the project's test framework from the codebase before writing tests:

- Check for existing test files and their patterns
- Match the naming conventions and structure already in use
- Use the same test runner and assertion style as the rest of the project

If no existing tests exist, ask which framework to use before writing.
