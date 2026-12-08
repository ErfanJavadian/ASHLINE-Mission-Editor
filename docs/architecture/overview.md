# Architecture overview

**Status:** Proposed; engine and implementation stack remain undecided

## Architectural direction

Start with an engine-independent mission domain model and validator. Keep file format, domain rules, editor presentation, and future engine integration as separate boundaries.

## Logical components

1. **Mission Domain** — canonical concepts and invariants for missions, objectives, events, conditions, and transitions.
2. **Serialization** — reads and writes a versioned mission document format.
3. **Validation** — checks schema, references, graph structure, and selected gameplay logic constraints.
4. **Editor UI** — future interface for creating and editing mission documents.
5. **Preview/Simulation** — future controlled evaluation of mission flow.
6. **Engine Adapter** — future translation between validated mission data and the selected game's runtime.

## Dependency direction

- The domain model must not depend on the editor UI.
- The validator depends on the domain model and serialized mission representation.
- The editor uses domain services and validation results.
- Engine-specific code belongs behind an adapter boundary.
- The core data contract must not contain engine-specific object references.

## Mission flow representation

The mission should be modeled as an explicit directed graph:

- nodes represent objectives or meaningful mission states;
- edges represent allowed progression;
- conditions may guard transitions;
- events may activate, complete, or update objectives.

The model must distinguish required progression from optional player activities. Optional activities must not accidentally block completion of the main mission.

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
- Visual graph layout and editing interaction
- Engine integration API and runtime responsibilities
- Whether mission simulation belongs in the editor or game runtime

These decisions require an evaluation before implementation.
