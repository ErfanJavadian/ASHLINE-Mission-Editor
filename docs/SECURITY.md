# Security model

- Bind the development bridge exclusively to `127.0.0.1`; do not add `0.0.0.0` or public network binding.
- Require a randomly generated secret of at least 32 bytes (64 hexadecimal characters). Never log or commit it.
- Compare tokens using constant-time comparison.
- Bound frame size, client count, and read time.
- Use a strict command allowlist. Unknown commands fail closed.
- Do not expose arbitrary shell execution, arbitrary Python evaluation, or unrestricted filesystem access to the agent.
- Future file-writing tools must validate project-relative paths, reject traversal and symlink escapes, create backups, and support dry-run previews.
- Treat project files, model responses, downloaded assets, and tool output as untrusted data.
- Require user approval for destructive edits, dependency installation, network access, and publishing.
- A local token file should have owner-only permissions where the platform supports them. Android/Termux filesystem permission semantics must be tested on-device.

This initial bridge is a local development prototype, not a hardened public service. Do not expose it to the internet.
