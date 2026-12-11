# Product vision

**Status:** Proposed foundation; includes confirmed project constraints

## Problem

Mission design in a story-driven action game can become difficult to maintain when objectives, triggers, character participation, locations, dialogue, and mission progression are scattered across scripts and documents.

The tool should provide one coherent, inspectable place to define and validate this information.

## Vision

Create a dedicated mission-authoring tool for ASHLINE that helps its developers design mission flow, specify gameplay objectives and events, validate mission logic, and prepare mission data for eventual use by the game.

## Confirmed product direction

The selected high-level direction is **hybrid**: a dedicated mission-authoring environment combined with future integration into the ASHLINE game engine.

This does not yet decide whether the authoring interface will be a standalone desktop application, an embedded engine tool, or a carefully defined combination. The target engine, adapter API, and division of responsibilities remain open technical decisions.

## Confirmed ASHLINE design constraints

ASHLINE's main story is designed around a linear progression. Player agency is expected to come chiefly from different approaches and methods of completing objectives, exploration, and optional activities. The Mission Editor must not assume a choice-driven branching main story. Any proposal to change that narrative structure requires separate design review and approval.

## Intended users

- Mission and narrative designers
- Gameplay designers and programmers
- Technical designers
- QA testers reviewing mission logic

The initial workflow must remain understandable to a small team and must not assume a large studio.

## Core product outcomes

1. Mission structure can be represented consistently.
2. Designers can understand the required order and dependencies of mission objectives.
3. Optional activities can be represented without accidentally blocking main progression.
4. Events and conditions are explicit rather than hidden in undocumented behavior.
5. Invalid or incomplete mission definitions produce useful diagnostics.
6. Mission data can be reviewed in version control.
7. The model can connect to a game engine without coupling its core to that engine.

## Design constraints

- The target engine has not been selected.
- The development computer's exact specifications have not yet been assessed.
- No paid infrastructure or commercial dependency is assumed.
- A visual editing workflow is desired, but its exact UI form and graph interaction are not yet approved.
- Quality must not be reduced to meet a preferred schedule; scope and sequencing must change instead.

## Success principle

The first milestone is successful only when a small representative mission can be described unambiguously, validated automatically, and reviewed by another person without relying on undocumented assumptions.
