# Project-governing principles

**Status:** Approved project rule  
**Applies to:** ASHLINE Mission Editor, future ASHLINE tools, and the ASHLINE game itself

## 1. Quality is never traded for speed

The project must never prefer finishing sooner over achieving the required quality.

A deadline, estimate, desire to move quickly, or pressure to show progress is not a valid reason to:

- skip required analysis or design work;
- bypass tests, reviews, or quality gates;
- accept a known critical defect;
- leave important behavior ambiguous while presenting it as complete;
- weaken an acceptance criterion without an explicit, documented decision.

## 2. What to do when time and quality conflict

Change the plan, not the quality bar.

In order of preference:

1. reduce or split the scope while preserving the quality of the included work;
2. defer a non-essential feature;
3. revise the schedule or milestone boundary;
4. keep the work in progress until its acceptance criteria are met.

A smaller, reliable result is preferable to a larger result whose quality has been compromised.

## 3. Evidence is required for completion

A task or milestone may be called complete only when:

- its requirements and scope are clear;
- its acceptance criteria are satisfied;
- required tests have been run and their results recorded;
- the work has received the required review;
- no unresolved critical defect remains within the declared scope;
- known limitations and deferred work are documented.

Never claim that something was tested, verified, or completed unless that work actually happened.

## 4. Quality review is part of every stage

Every meaningful stage of tool development and game development must include a rigorous review for:

- correctness and internal consistency;
- consistency with previously approved decisions;
- completeness against the stage's scope;
- technical and practical feasibility;
- defects, edge cases, and failure modes;
- test coverage and quality evidence.

Findings must be classified by severity, assigned a clear resolution or deferral decision, and rechecked after changes.

## 5. No endless polishing without a standard

Quality is not an excuse for vague, endless perfectionism. Each stage must have explicit acceptance criteria. Work continues until those criteria are met; any change to the criteria must be justified, documented, and approved rather than made merely to save time.

## 6. Conflict-resolution rule

When speed, scope, cost, hardware limits, or convenience conflict with quality, do not silently lower the quality standard. Reassess the scope, implementation approach, or schedule and document the decision.

This rule is non-negotiable across the project.
