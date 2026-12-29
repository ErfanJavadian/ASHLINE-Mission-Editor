# Roadmap

## M0 — Repository and safe plugin foundation
- [x] Establish repository layout and engineering policy.
- [x] Add a Godot editor dock in read-only mode.
- [x] Add authenticated loopback Python bridge with ping/status only.
- [x] Add unit tests for authentication, commands, and oversized frames.
- [ ] Run Python tests on the target Termux environment.
- [ ] Enable plugin in Godot 4.8 and inspect editor/runtime logs.

## M1 — Reliable plugin/bridge integration
- [ ] Implement Godot-side TCP client, framing, handshake, timeout, reconnect, and cancellation.
- [ ] Add protocol contract tests and compatibility/version negotiation.
- [ ] Add structured logs with secret redaction.

## M2 — Read-only project intelligence
- [ ] Project inventory and resource graph.
- [ ] Scene/script metadata inspection.
- [ ] Godot version and project settings report.
- [ ] Search and diagnostics with bounded output.

## M3 — Safe editing tools
- [ ] Diff preview, backups, allowlisted paths, path traversal protection.
- [ ] Explicit approval gates and rollback.
- [ ] Atomic writes and change journal.

## M4 — Agent runtime
- [ ] Provider-neutral model interface.
- [ ] Planner, task graph, tool registry, context manager, and budgets.
- [ ] Durable queue, checkpoints, retries, idempotency, and resume.
- [ ] Human review and quality gates.

## M5 — Specialist agents and studio platform
- [ ] Explicit contracts for programming, gameplay, art, animation, narrative, audio, level design, and QA specialists.
- [ ] Multi-project orchestration, team permissions, audit logs, and dashboards.

## Always-on execution
- [ ] Separate remote worker from the mobile editor plugin.
- [ ] Persist work so a remote worker can resume after restarts.
- [ ] Define service supervision, backups, monitoring, cost limits, and incident handling.
- Note: a fully powered-off phone cannot run local processes. Continuous work requires an always-on remote machine/server.
