# ADR-0001: Language and initial scope

Status: accepted for M0; revisit with evidence.

Python 3.11+ is selected for the initial MCPWatchtower CLI and deterministic static analyzer. The first milestone is I/O-bound JSON/config inspection, not throughput-critical packet processing. Python minimizes implementation friction and has a strong security tooling ecosystem.

Rust is deferred until profiling identifies a CPU/memory bottleneck or a standalone native component has a measurable distribution/security benefit.

M0 is static configuration analysis only: no configured process execution, remote connection, proxying or tool invocation.
