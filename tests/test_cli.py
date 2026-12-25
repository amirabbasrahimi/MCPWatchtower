import json

from mcpwatchtower.cli import main


def test_json_cli_contract_and_high_severity_exit_code(monkeypatch, capsys, tmp_path):
    config = {
        "mcpServers": {
            "local": {
                "command": "bash",
                "args": ["-lc", "echo safe"],
                "env": {"API_KEY": "must-not-be-emitted"},
            }
        }
    }
    config_path = tmp_path / "mcp.json"
    config_path.write_text(json.dumps(config), encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["mcpwatchtower", str(config_path), "--json"])

    assert main() == 1

    output = capsys.readouterr().out
    findings = json.loads(output)
    assert isinstance(findings, list)
    assert {item["rule_id"] for item in findings} == {"EXEC001", "SEC001"}
    assert all(
        set(item) == {"rule_id", "severity", "title", "message", "server"}
        for item in findings
    )
    assert all(item["server"] == "local" for item in findings)
    assert "must-not-be-emitted" not in output


def test_json_cli_returns_zero_when_no_high_or_critical_findings(
    monkeypatch, capsys, tmp_path
):
    config_path = tmp_path / "empty.json"
    config_path.write_text("{}", encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["mcpwatchtower", str(config_path), "--json"])

    assert main() == 0

    findings = json.loads(capsys.readouterr().out)
    assert len(findings) == 1
    assert findings[0]["rule_id"] == "CFG001"
    assert findings[0]["severity"] == "info"
