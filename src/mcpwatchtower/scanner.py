"""Offline static analysis for MCP JSON configurations."""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

_SECRET_NAME = re.compile(r"(TOKEN|SECRET|PASSWORD|API[_-]?KEY|PRIVATE[_-]?KEY)", re.I)
_SHELLS = {"sh", "bash", "zsh", "cmd", "powershell", "pwsh"}


@dataclass(frozen=True, slots=True)
class Finding:
    rule_id: str
    severity: str
    title: str
    message: str
    server: str | None = None

    def to_dict(self) -> dict[str, str | None]:
        return asdict(self)


def analyze_document(document: Any) -> list[Finding]:
    if not isinstance(document, dict):
        return [
            Finding("CFG000", "high", "Invalid configuration", "Root JSON value must be an object.")
        ]
    servers = document.get("mcpServers", document.get("servers", {}))
    if not isinstance(servers, dict) or not servers:
        return [Finding("CFG001", "info", "No MCP servers found", "No server mapping was found.")]
    findings: list[Finding] = []
    for name, cfg in sorted(servers.items(), key=lambda item: str(item[0]).casefold()):
        if not isinstance(cfg, dict):
            findings.append(
                Finding(
                    "CFG002",
                    "high",
                    "Invalid server entry",
                    "Server entry must be an object.",
                    str(name),
                )
            )
            continue
        command = str(cfg.get("command", ""))
        args = cfg.get("args", [])
        args_text = " ".join(map(str, args)) if isinstance(args, list) else str(args)
        combined = f"{command} {args_text}".lower()
        if command.lower() in _SHELLS:
            findings.append(
                Finding(
                    "EXEC001",
                    "high",
                    "Shell wrapper used",
                    "Review shell command construction and injection exposure.",
                    str(name),
                )
            )
        if re.search(r"\b(curl|wget)\b.*\|\s*(sh|bash)\b", combined):
            findings.append(
                Finding(
                    "EXEC002",
                    "critical",
                    "Remote script execution pattern",
                    "Download-and-pipe-to-shell pattern detected.",
                    str(name),
                )
            )
        if "@latest" in combined:
            findings.append(
                Finding(
                    "SUP001",
                    "medium",
                    "Unpinned package reference",
                    "Pin runtime package versions to reduce supply-chain drift.",
                    str(name),
                )
            )
        env = cfg.get("env", {})
        if isinstance(env, dict):
            keys = sorted(str(k) for k in env if _SECRET_NAME.search(str(k)))
            if keys:
                findings.append(
                    Finding(
                        "SEC001",
                        "medium",
                        "Sensitive environment variables configured",
                        "Sensitive variable names: "
                        + ", ".join(keys)
                        + ". Values are never emitted.",
                        str(name),
                    )
                )
        url = cfg.get("url")
        if isinstance(url, str) and url.lower().startswith("http://"):
            findings.append(
                Finding(
                    "NET001",
                    "high",
                    "Unencrypted remote endpoint",
                    "Remote endpoint uses HTTP rather than HTTPS.",
                    str(name),
                )
            )
        elif isinstance(url, str) and not url.lower().startswith("https://"):
            findings.append(
                Finding(
                    "NET002",
                    "medium",
                    "Unrecognized endpoint scheme",
                    "Verify endpoint transport and trust boundary.",
                    str(name),
                )
            )
        if not command and not url:
            findings.append(
                Finding(
                    "CFG003",
                    "high",
                    "Missing transport target",
                    "No command or remote URL configured.",
                    str(name),
                )
            )
    return findings


def scan_file(path: Path) -> list[Finding]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return [
            Finding(
                "IO001", "high", "Configuration unreadable", type(exc).__name__ + ": " + str(exc)
            )
        ]
    return analyze_document(data)
