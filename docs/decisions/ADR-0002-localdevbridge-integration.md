# ADR-0002: Optional LocalDevBridge integration

**Status:** Accepted for design; JSON CLI contract test added.
**Date:** 2026-12-25

## Context

LocalDevBridge is a separate remote MCP gateway and local Agent. MCPWatchtower is a local-first static MCP configuration analyzer. Their security responsibilities overlap, but merging the repositories or making either a runtime dependency of the other would weaken independent reuse and release boundaries.

## Decision

Keep MCPWatchtower standalone. Offer an optional local CLI integration to LocalDevBridge:

- LocalDevBridge explicitly asks the owner to select a configuration file.
- The LocalDevBridge Agent invokes the installed mcpwatchtower executable with an argument array and no shell.
- MCPWatchtower performs static analysis only and emits machine-readable JSON.
- The caller validates the output and presents bounded findings to the owner.
- Initial integration is advisory only. MCPWatchtower does not silently disable, rewrite, approve or execute a configured MCP server.

The integration must work when LocalDevBridge is absent. MCPWatchtower must never require Cloudflare, an account, an internet connection or a LocalDevBridge service.

## Existing interface

The current CLI supports: mcpwatchtower <config-path> --json

It emits a JSON array with rule_id, severity, title, message and server (nullable). Exit code 1 indicates at least one high/critical finding and may still accompany valid JSON. Consumers must distinguish that from an execution failure.

A dedicated contract test now exists in tests/test_cli.py. It verifies:
- JSON output is an array.
- Finding keys remain rule_id, severity, title, message and server.
- High/critical findings produce exit code 1.
- Informational-only findings produce exit code 0.
- Secret values are not emitted.

Any future breaking change to this interface must update the contract test and LocalDevBridge adapter together.

## Security requirements

- Use subprocess argument arrays; never shell-interpolate file paths or values.
- Require explicit user-selected input paths.
- Bound execution time and stdout/stderr size.
- Never emit secret values; preserve the existing no-secret-output behavior.
- Do not upload source configuration, environment variables, credentials or full local paths to remote services.
- Keep the integration optional and local-only.

## Consequences

- Both projects remain independently installable, testable and publishable.
- MCPWatchtower gains a practical integration consumer without becoming a gateway or proxy.
- A stable CLI contract is now covered by automated tests.
- Runtime scanning, automatic enforcement and MCP tool execution remain outside current scope.

## Related project

LocalDevBridge: ../LocalDevBridge/docs/decisions/ADR-0002-mcpwatchtower-integration.md
