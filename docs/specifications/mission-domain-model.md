# Mission domain model — initial specification

**Status:** Draft for review; not a frozen data contract

## 1. Mission

A mission is a versioned, uniquely identified unit of authored gameplay.

Candidate fields:

- `id`: stable unique identifier
- `schema_version`: data contract version
- `title`: designer-facing title
- `summary`: short purpose
- `entry_node_id`: initial flow node
- `nodes`: objective and event nodes
- `transitions`: directed progression links
- `metadata`: optional authoring metadata

## 2. Node types

Initial candidate node types:

- **Objective:** a task or state the player can complete or reach.
- **Event:** a mission occurrence that changes mission state or triggers authored behavior.
- **Terminal:** a successful or failed mission ending.

Node identity must be independent of its display label.

## 3. Objectives

Candidate objective properties:

- stable ID
- title and player-facing description
- objective category
- completion criteria reference
- optional/required designation
- optional prerequisite references

The first data contract must avoid embedding arbitrary executable code in mission files.

## 4. Events

An event describes a named occurrence in the mission domain. Its exact payload and execution semantics must be specified before runtime implementation.

Examples for discussion: entering a defined area, receiving a dialogue signal, discovering evidence, or completing an objective.

## 5. Conditions and transitions

A transition connects one node to another. It may include a condition expression evaluated by a future, explicitly defined condition system.

The first version should use a constrained, declarative condition format—not unrestricted scripts.

## 6. Required invariants

- Every ID is unique within its defined scope.
- The entry node exists.
- Every referenced node exists.
- Transitions do not reference missing endpoints.
- Terminal nodes have no outgoing progression unless a later specification explicitly permits it.
- Required objectives must be reachable from the entry node.
- Optional branches must be clearly marked.
- Mission data must declare its schema version.

## 7. Unresolved questions

- Can one objective have multiple completion conditions?
- How are parallel objectives represented?
- How does the design distinguish fail states, soft failure, and optional failure?
- Are loops allowed, and under what safeguards?
- How are checkpoints and save/load boundaries represented?
- What is the precise condition-expression grammar?
- Which gameplay systems emit events to the mission runtime?

Do not treat this draft as a final schema until these questions have been resolved and reviewed.
