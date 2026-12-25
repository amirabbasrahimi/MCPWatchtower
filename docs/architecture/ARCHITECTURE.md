# Initial Architecture

Single-process Python CLI, no runtime service, database, network client or mandatory third-party runtime dependency.

CLI -> JSON loader -> server entries -> deterministic rule checks -> human/JSON findings.

The scanner never executes configured commands, expands environment variables or connects to configured URLs. Runtime inspection must be a separately gated subsystem.
