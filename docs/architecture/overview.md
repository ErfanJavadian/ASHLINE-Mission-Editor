# Architecture overview

**Status:** Proposed; target engine and implementation stack remain undecided

## Architectural direction

The approved high-level product direction is hybrid: a dedicated mission-authoring environment with future integration into the selected ASHLINE game engine.

Keep the mission domain model engine-independent. The authoring interface and future engine integration must communicate through explicit, versioned contracts. Whether the authoring UI is a standalone application, an embedded engine tool, or a combination remains open and must be decided through technical evaluation.

## Logical components

1. **Mission Domain** — canonical concepts and invariants for missions, objectives, events, conditions, and transitions.
2. **Serialization** — reads and writes a versioned mission document format.
3. **Validation** — checks schema, references, graph structure, and selected gameplay logic constraints.
4. **Authoring UI** — dedicated interface for creating and editing mission documents; exact form remains open.
5. **Preview/Simulation** — future controlled evaluation of mission flow.
6. **Engine Adapter** — future translation between validated mission data and the selected game's runtime.

## Dependency direction

- The domain model must not depend on the authoring UI.
- The validator depends on the domain model and serialized mission representation.
- The authoring UI uses domain services and validation results.
- Engine-specific code belongs behind an adapter boundary.
- The core data contract must not contain engine-specific object references.

## Mission flow representation

Mission progression is expected to use explicit, inspectable relationships, but its exact graph semantics are not yet approved.

The model must preserve ASHLINE's confirmed design constraints:

- the main story progresses along a linear required sequence;
- bounded optional activities may be attached to or made available alongside that progression;
- player approach variations describe different methods of achieving an objective and must not automatically create alternate main-story paths;
- an optional activity must not accidentally block or invalidate required progression.

Do not assume that every gameplay event is a progression node. The specification must distinguish external gameplay signals from mission-flow elements if they have different semantics.

## Reliability requirements

- Stable IDs; display names are not identifiers.
- Explicit schema version.
- Deterministic validation results.
- No silent loss of unknown data during read/write operations.
- Clear diagnostics that identify the affected mission element.
- Automated tests for parsing, validation, and migration behavior.

## Open architecture decisions

- Implementation language and UI framework
- Target operating systems
- Mission document serialization format
- Standalone versus embedded authoring UI responsibilities
- Exact flow graph semantics and visual editing interaction
- Engine integration API and runtime responsibilities
- Whether mission simulation belongs in the editor or game runtime

These decisions require an evaluation before implementation.
