# Architecture

## Product boundary

ASHLINE AI STUDIO is intended to become a multi-project, multi-agent game-production platform. The first deliverable is deliberately much smaller: a Godot 4 editor dock and a local authenticated bridge. No LLM is bundled, and no autonomous code or scene editing is enabled in milestone 0.

## Components

1. **Godot editor adapter** (`godot/addons/ashline_ai_studio`): UI and Godot-native project inspection. It must not own long-running orchestration or model reasoning.
2. **Local bridge** (`server/`): narrow authenticated transport, loopback-only by default, bounded messages, explicit command allowlist.
3. **Agent runtime (future)**: planning, tool selection, model integration, retries, budgets, cancellation, and durable task orchestration. It is not implemented yet.
4. **Persistent task store (future)**: durable task state, checkpoints, idempotency keys, audit trail, and safe resume.
5. **Remote worker (future)**: optional cloud execution for work that must continue when the phone is asleep or powered off. A powered-off phone cannot execute local work; remote infrastructure must be online and reachable.

## Design constraints

- Godot 4 only; verify APIs against the exact editor version before claiming compatibility.
- Keep model providers replaceable behind an interface.
- Keep the platform core independent of Godot; engine adapters are plugins.
- Use capability-scoped tools. Read-only inspection precedes write access.
- Destructive operations require explicit approval and backups.
- Every task has acceptance criteria, bounded retries, timeout/cancellation, and a verifiable result.
- Persist task state before external side effects; use idempotency and recovery logic.
- Specialist agents are workers with explicit contracts, not unconstrained peers.

## Initial data flow

Godot dock → authenticated loopback bridge → (future) agent runtime → allowlisted tool → Godot adapter response.

The current dock only displays a read-only top-level project overview. The bridge currently exposes only `ping` and `bridge_status` to authenticated clients.
