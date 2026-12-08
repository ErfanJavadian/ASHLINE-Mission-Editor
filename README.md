# ASHLINE Mission Editor

**Status:** Architecture and repository foundation  
**Project type:** Dedicated mission-authoring tool for the ASHLINE game  
**Current stage:** Pre-implementation  
**Engine integration:** Not selected

## Purpose

ASHLINE Mission Editor is intended to become a dedicated authoring environment for designing, organizing, validating, and testing game missions.

The tool should let developers describe mission structure and behavior through explicit data and visual workflows, rather than requiring every mission change to be implemented directly in gameplay code.

## Product principles

1. **Mission logic first:** represent objectives, events, conditions, dependencies, and outcomes clearly.
2. **Validation before execution:** detect missing references, unreachable objectives, invalid transitions, and inconsistent mission definitions.
3. **Engine independence at the foundation:** keep the mission model separate from any specific game engine until an integration target is deliberately selected.
4. **Inspectable and testable data:** mission definitions should be readable, versionable, diffable, and suitable for automated tests.
5. **Incremental scope:** build a small, reliable foundation before adding advanced visual editing or runtime integration.
6. **No unsupported assumptions:** unresolved design and technical decisions must remain documented as open questions.

## Initial scope

The first product milestone is a reliable mission-definition foundation:

- a documented mission data model;
- objective and event relationships;
- conditions and transitions;
- validation rules with actionable diagnostics;
- sample mission data;
- automated tests for the model and validator.

A graphical node editor, engine plugin, runtime execution layer, and specific engine adapter are **not yet committed**. They will be evaluated after the core requirements and hardware constraints are understood.

## Repository map

- `docs/product/` — product vision and scope
- `docs/architecture/` — system boundaries and technical architecture
- `docs/specifications/` — mission data model and behavior specifications
- `docs/quality/` — quality gates and acceptance criteria
- `src/` — future implementation
- `tests/` — automated tests
- `examples/` — illustrative mission definitions
- `assets/` — editor resources, when needed

## Development rules

- Keep approved requirements separate from proposals.
- Record important decisions and their rationale.
- Do not select an engine, framework, or language without a documented evaluation.
- Every implemented feature must have tests and acceptance criteria.
- Do not mark a milestone complete until its review has passed.

## Current limitations

This repository is being prepared before the target game engine and development environment have been selected. The initial work therefore focuses on architecture, requirements, data contracts, and validation design—not engine-specific code.

## Language

The project may use English identifiers and technical terminology in code. Product and architecture documentation can be maintained in Persian where that best supports the project owner and contributors.
