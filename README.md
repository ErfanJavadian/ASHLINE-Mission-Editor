# ASHLINE Mission Editor

**Status:** Architecture and repository foundation  
**Project type:** Dedicated mission-authoring tool for the ASHLINE game  
**Current stage:** Pre-implementation  
**Product direction:** Hybrid authoring environment with future game-engine integration  
**Target engine:** Not selected

## Purpose

ASHLINE Mission Editor is intended to become a dedicated authoring environment for designing, organizing, validating, and testing game missions.

The product direction is hybrid: a dedicated mission-authoring workflow is combined with later integration into the selected ASHLINE game engine. The exact editor interface, engine, adapter API, and runtime responsibilities remain open until they are evaluated and approved.

The tool should let developers describe mission structure and behavior through explicit data and visual workflows, rather than requiring every mission change to be implemented directly in gameplay code.

## Product principles

1. **Mission logic first:** represent objectives, events, conditions, dependencies, and outcomes clearly.
2. **Validation before execution:** detect missing references, unreachable objectives, invalid transitions, and inconsistent mission definitions.
3. **Engine-independent core:** keep the mission model separate from any specific game engine; connect it through a deliberate integration boundary.
4. **Inspectability and testability:** mission definitions should be readable, versionable, diffable, and suitable for automated tests.
5. **Incremental scope:** build a small, reliable foundation before adding advanced visual editing or runtime integration.
6. **No unsupported assumptions:** unresolved design and technical decisions must remain documented as open questions.
7. **Quality over schedule:** never lower the quality standard merely to finish sooner. When necessary, reduce or defer scope instead. See [the project-governing principles](docs/quality/project-governing-principles.md).

## ASHLINE-specific mission constraints

The mission-authoring model must preserve the approved direction of ASHLINE:

- the main story follows a linear progression;
- player freedom is expressed mainly through approaches, methods, exploration, and bounded optional activities;
- optional activities must not accidentally block or invalidate the main mission;
- a branching main narrative must not be assumed unless separately designed and approved.

These are game-design constraints. Their exact representation in the data model still requires detailed specification.

## Initial milestone

The first milestone is a reliable mission-definition foundation:

- a documented, versioned mission data model;
- clearly defined objective, event, condition, and transition behavior;
- representation of the linear main progression and bounded optional activities;
- validation rules with actionable diagnostics;
- representative sample mission data;
- automated tests for the model and validator.

A particular graph-canvas design, exact desktop/embedded UI form, selected engine, engine plugin, and runtime implementation are not yet approved. The hybrid product direction is approved at a high level; its technical boundaries still require design.

## Repository map

- `docs/product/` — product vision and scope
- `docs/architecture/` — system boundaries and technical architecture
- `docs/specifications/` — mission data model and behavior specifications
- `docs/quality/` — governing principles, quality gates, and audit records
- `src/` — future implementation
- `tests/` — automated tests
- `examples/` — illustrative mission definitions
- `assets/` — editor resources, when needed

## Development rules

- Keep approved requirements separate from proposals.
- Record important decisions and their rationale.
- Do not select an engine, framework, or language without a documented evaluation.
- Every implemented feature must have tests and acceptance criteria.
- Perform a rigorous review after every meaningful stage.
- Never bypass a quality gate to save time; change the scope or plan instead.
- Do not mark a milestone complete until its review has passed.

## Current limitations

This repository is being prepared before the target game engine and development environment have been selected. The initial work therefore focuses on architecture, requirements, data contracts, and validation design—not engine-specific code.

## Language

The project may use English identifiers and technical terminology in code. Product and architecture documentation can be maintained in Persian where that best supports the project owner and contributors.
