# Roadmap

## M0 — Safe local foundation
- [x] Python package, CLI, offline static JSON scanner.
- [x] Initial deterministic checks, tests, Docker, Compose and CI.
- [ ] Verify lint, tests and container locally.
- [ ] Set repository-local Git identity and create reviewed local commit.

## M1 — Inventory and policy
Explicit config discovery, normalized client formats, rule metadata, severity/confidence/remediation, JSON and SARIF output.

## M2 — Trusted baseline and drift
User-approved content-addressed snapshots; detect changes in commands, arguments, endpoints and tool metadata; explain deltas without auto-approval.

## M3 — Opt-in runtime inspection
Controlled MCP handshake, strict timeouts, process isolation and output limits. Never invoke tools during discovery.

## M4 — Release readiness
Ubuntu/Windows tests, threat model, SBOM, dependency review, reproducible container build and release automation.
