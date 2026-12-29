# ASHLINE AI STUDIO

A modular, Godot 4-focused AI game-development platform. This repository starts with a safe editor-plugin shell and a small authenticated local Python bridge. It is an engineering foundation, not yet an autonomous game-making agent.

## Current milestone

**Milestone 0 — foundation:** repository governance, a Godot EditorPlugin dock, a loopback-only authenticated Python bridge, and automated bridge tests.

## Repository map

- `godot/addons/ashline_ai_studio/` — Godot EditorPlugin.
- `server/` — Python bridge service.
- `tests/` — automated Python tests.
- `docs/` — architecture, security, roadmap, and verification policy.

## Requirements

- Godot 4.x (target the installed 4.8 editor; verify minor-version compatibility in Godot before release).
- Python 3.11+ for the bridge and tests.
- No third-party Python runtime dependencies in the initial bridge.

## Run bridge tests

```bash
python -m unittest discover -s tests -v
```

## Run the bridge

Generate a private token and start the server:

```bash
python -c "import secrets,pathlib; p=pathlib.Path('.bridge_token'); p.write_text(secrets.token_hex(32)); p.chmod(0o600)"
export ASHLINE_BRIDGE_TOKEN="$(cat .bridge_token)"
python -m server.bridge_server
```

The bridge binds only to `127.0.0.1`. Never commit `.bridge_token` or expose this development bridge to a network interface.

## Install the Godot plugin

Copy `godot/addons/ashline_ai_studio/` into a Godot project's `addons/ashline_ai_studio/`, then enable **ASHLINE AI STUDIO** under Project → Project Settings → Plugins. The first milestone provides a dock shell and read-only project overview; it does not yet execute agent-generated edits.

## Engineering rules

1. Inspect before modifying; preserve existing project behavior by default.
2. Define acceptance criteria before implementation.
3. Keep changes small, reversible, and reviewable.
4. Test code and integration; report exactly what was and was not tested.
5. Never claim Godot runtime validation unless the editor actually ran the plugin.
6. Require explicit approval for destructive or broad file changes.
7. Treat model output, project files, and tool results as untrusted input.
8. Persist task state before long-running work; resume safely after interruption.

See `docs/ARCHITECTURE.md`, `docs/SECURITY.md`, and `docs/ROADMAP.md`.
