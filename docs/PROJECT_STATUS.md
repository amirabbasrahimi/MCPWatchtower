# Project Status

Updated: 2026-12-25 | Version: 0.1.0-dev | Stage: M0 foundation

## Environment
Ubuntu 24.04.5 LTS x86_64; Python 3.11.9; Git 2.43.0; Docker 29.10.2; Compose 5.8.1; 16 GB RAM; approximately 5.6 GB free on /home. GitHub CLI authenticated; Git author identity not configured.

## Implemented
Initial Python package and CLI; offline JSON scanner; checks for shell wrappers, remote script piping, @latest references, sensitive environment variable names, HTTP endpoints and missing targets; secret values excluded from findings; tests, Docker, Compose, CI and example config.

## Not verified
Dependency install, lint/tests, image build/run, Git commit, remote creation, push and Actions execution. Runtime MCP inspection and baseline/drift engine are future work.

## Constraints
Disk space is limited. Avoid heavy images and unnecessary dependencies. Rust is deferred until profiling demonstrates a need. Public GitHub publication requires explicit confirmation.

## Verification update — 2026-12-25
- Shared root virtual environment created; editable package and dev dependencies installed.
- Ruff format/check: passed.
- Pytest: 4 passed.
- Docker image built successfully; Compose smoke test passed with the sample config (0 findings, expected).
- Image size reported by Docker: approximately 187 MB.
- Git initialized on main; initial commit 293ffac; latest commit 8a4f1a4; working tree clean. No remote, push or hosted Actions run.

## Docker optimization update — 2026-12-25
- Replaced python:3.11-slim with python:3.11-alpine after verifying package compatibility.
- Removed the Debian-specific useradd command; runtime uses numeric non-root UID/GID 10001.
- Rebuilt both images and reran Compose smoke tests successfully.
- Automated regression coverage now includes critical remote download-and-pipe-to-shell detection.
