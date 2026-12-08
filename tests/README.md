# Tests

Automated tests will be organized around the mission domain, serialization, validation, and later editor behavior.

Every implemented rule should have:

- at least one valid example;
- at least one invalid or boundary example where applicable;
- an expected diagnostic or result;
- a regression test when a defect is fixed.

The test framework will be selected together with the implementation stack.
