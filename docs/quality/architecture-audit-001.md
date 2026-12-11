# Architecture audit 001 — Mission Editor foundation

**Review date:** 2026-12-11  
**Review scope:** Initial repository structure and all existing product, architecture, specification, and quality documents  
**Status:** Initial audit findings; not a final mission-domain specification

## 1. Executive result

The repository is a sound documentation-first foundation. Its strongest decisions are the separation of the mission domain from the UI and engine, explicit schema versioning, stable identifiers, deterministic validation, and the refusal to begin implementation before important decisions are reviewed.

However, the repository is **not ready for implementation**. The principal blocker is not the choice of programming language; it is the incomplete definition of mission behavior. Writing code now would force the implementation to invent rules that have not yet been approved.

## 2. Findings by severity

### Blocker — must be resolved before the affected implementation

#### A-01. The approved hybrid product direction is not reflected accurately

**Evidence:** The README says the graphical editor and engine plugin are not committed; the product vision says the visual editor's technical form is undecided. Those statements do not clearly record the selected high-level direction: a hybrid Mission Editor with a dedicated authoring environment and later integration with the selected game engine.

**Risk:** Future design work could drift toward a standalone-only or engine-only product.

**Required correction:** Record the hybrid direction as approved at product level, while keeping the exact editor UI, target engine, adapter API, and runtime responsibilities open until evaluated.

#### A-02. The mission model does not yet encode ASHLINE's confirmed narrative structure

**Evidence:** The architecture describes a general directed graph with optional branches, but it does not explicitly state the game's required structure.

**Requirement to preserve:** ASHLINE's main story progression is linear. Player freedom is primarily expressed through methods of completing objectives, exploration, and bounded optional activities—not by assuming a branching main narrative.

**Risk:** An unrestricted branching graph could create unnecessary complexity and silently change the intended story design.

**Required correction:** Make the linear main-story spine and bounded optional branches explicit design constraints. Any proposal for divergent main-story routes must be reviewed separately rather than assumed.

#### A-03. Event meaning is ambiguous

**Evidence:** Events are listed as graph nodes, but the specification also describes events as occurrences emitted by gameplay systems, such as entering an area or receiving a dialogue signal.

**Risk:** The implementation may confuse a flow-control node with an event signal. That can cause inconsistent activation, completion, and transition behavior.

**Required correction:** Decide whether an event is (a) an external signal consumed by mission logic, (b) a flow node, or (c) two distinct concepts with different names and contracts. Define the event payload, source, timing, and handling rules before runtime code.

#### A-04. Objective and transition lifecycle semantics are incomplete

**Evidence:** The specification lists objective fields and transitions but does not define the lifecycle of an objective or when and how transitions are evaluated.

**Risk:** Different parts of the editor and game runtime could interpret the same mission data differently.

**Required correction:** Specify, at minimum, objective states and permitted state changes; activation and completion rules; how prerequisite dependencies work; when transition conditions are evaluated; how multiple eligible transitions are resolved; and how optional branches rejoin or end.

#### A-05. Mission outcome and failure semantics are unresolved

**Evidence:** Terminal nodes are described as successful or failed endings, while failure handling, soft failure, optional failure, and multiple completion conditions remain open questions.

**Risk:** A mission could be marked complete or failed inconsistently, or an optional task could accidentally fail the whole mission.

**Required correction:** Define mission success, mission failure, objective failure, optional-task failure, and any allowed recovery behavior before implementing these rules.

### Important — resolve during requirements and detailed design

#### A-06. Authoring workflows are not specified

The documents describe system components but not the complete designer workflow: creating a mission, adding and connecting elements, editing properties, validating, diagnosing errors, saving, reopening, and reviewing changes.

**Recommendation:** Define the core workflows and expected editor behavior before selecting a UI framework.

#### A-07. The acceptance criteria are not yet sufficiently testable

The current checklist identifies useful quality goals, but it does not yet give a representative mission fixture, test matrix, expected diagnostics, or measurable coverage of the edge cases above.

**Recommendation:** Build a requirements-to-tests matrix and a small representative mission specification before implementation.

#### A-08. Data evolution needs a defined policy

Schema versioning is required, and unknown-data preservation is mentioned, but migration, compatibility, and error behavior are not specified.

**Recommendation:** Define how older mission files are upgraded, how unsupported future versions are handled, and how data is protected against accidental loss.

#### A-09. Technical evaluation must include the actual development computer

The repository correctly leaves the language and framework open. The computer's exact CPU, memory, graphics capability, and operating system are still unknown.

**Recommendation:** Assess the available computer before choosing the toolchain. Do not select a heavy editor framework or engine integration based only on preference.

### Acceptable — deliberate decisions, not defects at this stage

- Keeping the core mission model engine-independent is a sound boundary.
- Deferring the target engine and engine adapter is appropriate until the engine and runtime contract are evaluated.
- Avoiding arbitrary executable code inside mission data is a good safety and maintainability constraint.
- Keeping the domain model in draft status is correct while semantics remain unresolved.
- Deferring cloud collaboration, multi-engine support, and a general-purpose visual-scripting system keeps the first milestone focused.

## 3. Required order of work

1. Confirm and document the hybrid product boundary and ASHLINE-specific mission constraints.
2. Define mission, objective, event, transition, and terminal semantics without choosing a programming language.
3. Write representative mission examples and a requirements-to-tests matrix.
4. Define the core authoring workflows and the first milestone's measurable acceptance criteria.
5. Inspect the development computer and evaluate suitable free technology options.
6. Only then approve the implementation stack and begin the first code milestone.

## 4. Audit decision

**Decision: Do not start implementation yet.**

The next design task is to complete the mission behavior specification, beginning with the distinction between the linear main-story progression, optional activities, and player approach variations. The quality-over-schedule rule in [project-governing-principles.md](project-governing-principles.md) applies to every item in this audit.

This audit is a review record, not permission to treat the proposed corrections as approved technical details. Any detailed semantics introduced later must be labeled approved, proposed, open, or deferred.
