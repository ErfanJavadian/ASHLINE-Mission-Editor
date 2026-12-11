# Product scope and non-goals

**Status:** Proposed initial scope; constrained by approved product direction

## Product direction

The approved high-level direction is a hybrid Mission Editor: a dedicated mission-authoring environment with future integration into the selected ASHLINE game engine. The exact form of the authoring UI, target engine, adapter, and runtime boundary remain open.

## Constraints inherited from ASHLINE

The model must support a linear main-story progression and bounded optional activities. Player approach variations are not automatically separate narrative branches. The tool must not become a general branching-story engine unless that capability is separately justified and approved.

## Initial milestone: mission-definition foundation

- Define a versioned mission data format.
- Define missions, objectives, events, conditions, and transitions.
- Define stable identifiers and reference rules.
- Specify the main progression and how bounded optional activities relate to it.
- Define objective lifecycle, event semantics, transition evaluation, and mission outcomes.
- Validate structural and logical consistency.
- Produce readable validation errors.
- Include representative sample mission data and automated tests.

## Candidate later milestones

These are possibilities, not commitments:

- Visual mission-flow canvas
- Property inspector for mission elements
- Dialogue and character assignment panels
- Location and gameplay encounter references
- Preview/simulation mode
- Import/export tools
- Integration with the selected game engine through an adapter or plugin
- Collaboration and designer review workflows

## Non-goals for the first milestone

- Building a new game engine
- Replacing the target game engine's level editor
- Creating 3D models, animation, terrain, or audio tools
- Implementing the complete ASHLINE gameplay runtime
- Building a general-purpose visual scripting platform
- Supporting multiple engines before one integration target is justified
- Assuming a branching main narrative
- Adding online accounts, cloud collaboration, or paid services

## Scope control

A feature enters the milestone only when it solves a defined mission-authoring problem, has acceptance criteria, and can be tested within the available hardware and development capacity. When quality and scope conflict, reduce or defer scope rather than weakening the quality standard.
