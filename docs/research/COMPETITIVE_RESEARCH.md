# Competitive Research — preliminary desk review

Date: 2026-12-25. This is not a full source-code or license audit.

## MCP security landscape
- MCP-Scan (Invariant Labs) offers static/dynamic scanning, prompt-injection and tool-poisoning checks, proxy, guardrails, tool pinning and config discovery. Some checks send tool names/descriptions to Invariant services; local-only mode exists with reduced checks.
- Hoop mcpproxy offers a security gateway, policy, approvals and tool fingerprint/rug-pull detection.

## Proposed differentiation
Avoid becoming another AI prompt-injection detector or full proxy. Focus on a small, auditable, local-first configuration posture and drift tool: deterministic checks, explicit scope, content-addressed baselines, clear evidence, JSON/SARIF, no mandatory remote analysis and low operational footprint.

## PassSculpt ecosystem
- Dropbox zxcvbn is an established pattern-matching estimator for common passwords, repeats, sequences, dates and keyboard patterns. It estimates guessability; it is not password hashing/storage.
- Python ports differ in maintenance. Verify current release, supported Python and license before pinning.
- HIBP Pwned Passwords can optionally use k-anonymity range queries; explain hash-prefix disclosure and retain offline mode.

## Sources
- https://github.com/mansilladev/mcp-scan
- https://github.com/hoophq/mcpproxy
- https://github.com/dropbox/zxcvbn
- https://github.com/dwolfhub/zxcvbn-python
- https://modelcontextprotocol.io/specification/2026-07-28
- https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
