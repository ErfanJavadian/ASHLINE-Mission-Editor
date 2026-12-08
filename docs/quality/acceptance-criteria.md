# Quality gates and acceptance criteria

**Status:** Initial proposed quality standard

## Documentation gate

- [ ] Every requirement is labeled approved, proposed, open, or deferred.
- [ ] No unresolved decision is represented as settled.
- [ ] Product scope and architecture do not contradict each other.

## Mission model gate

- [ ] Every mission has a stable ID and schema version.
- [ ] Duplicate IDs are rejected.
- [ ] Missing entry nodes and broken references are rejected.
- [ ] Unreachable required objectives are reported.
- [ ] Optional branches are distinguishable from required progression.
- [ ] Diagnostics identify the affected mission and element.
- [ ] Serialization round-trips preserve supported data.

## Validation gate

- [ ] Validation is deterministic for the same input.
- [ ] Invalid input does not crash the editor.
- [ ] Errors and warnings are distinguished.
- [ ] Automated tests cover valid and invalid mission examples.

## Release gate

A milestone is not complete merely because the code runs. It must pass its documented tests, have reviewed documentation, and have no unresolved critical defects within its declared scope.
