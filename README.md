# MCPWatchtower

Local-first security posture monitoring for Model Context Protocol deployments.

The first milestone is offline static analysis of explicitly supplied JSON configuration files. It never launches configured commands or contacts remote servers. The longer-term direction is auditable server inventory, approved baselines and configuration/tool-schema drift detection.

## Quick start

    python -m venv .venv
    . .venv/bin/activate
    pip install -e '.[dev]'
    mcpwatchtower examples/mcp-config.example.json
    pytest -q

## Docker

    docker compose run --rm mcpwatchtower

The container runs as non-root, read-only, with dropped Linux capabilities. Findings are indicators for human review, not proof of exploitability.

No telemetry, cloud service, model API or network access is required for static checks.
