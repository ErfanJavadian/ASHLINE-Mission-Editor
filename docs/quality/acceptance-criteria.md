# Quality gates and acceptance criteria

**Status:** Initial proposed quality standard

## Non-negotiable project rule

Quality must never be lowered merely to finish sooner. When time and quality conflict, revise the schedule, split the work, or reduce/defer scope. Do not bypass analysis, tests, reviews, or an acceptance criterion to create the appearance of progress.

This rule applies to every tool-development and game-development stage.

## Documentation gate

- [ ] Every requirement is labeled approved, proposed, open, or deferred.
- [ ] No unresolved decision is represented as settled.
- [ ] Product scope and architecture do not contradict each other.
- [ ] The work is consistent with all previously approved ASHLINE decisions.
- [ ] The stage's scope and acceptance criteria are clear enough to review.

## Mission model gate

- [ ] Every mission has a stable ID and schema version.
- [ ] Duplicate IDs are rejected.
- [ ] Missing entry nodes and broken references are rejected.
- [ ] Unreachable required objectives are reported.
- [ ] Optional branches are distinguishable from required progression.
- [ ] The linear main-story progression is preserved.
- [ ] Approach variations do not accidentally create alternate main-story paths.
- [ ] Diagnostics identify the affected mission and element.
- [ ] Serialization round-trips preserve supported data.

## Validation gate

- [ ] Validation is deterministic for the same input.
- [ ] Invalid input does not crash the editor.
- [ ] Errors and warnings are distinguished.
- [ ] Automated tests cover valid and invalid mission examples.
- [ ] Important boundary cases and previously fixed defects have regression tests.

## Review and release gate

A milestone is not complete merely because the code runs. It must:

- [ ] satisfy its documented acceptance criteria;
- [ ] pass all required tests, with results recorded;
- [ ] receive a rigorous review for correctness, consistency, completeness, and edge cases;
- [ ] have no unresolved critical defect within its declared scope;
- [ ] document known limitations and deferred work;
- [ ] have its completion verified rather than assumed.

A deadline or wish to move to the next stage cannot waive these requirements. If they are not met, the milestone remains in progress or its scope is reduced and reassessed.
