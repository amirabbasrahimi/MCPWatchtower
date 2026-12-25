"""MCPWatchtower CLI."""

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .scanner import scan_file


def main() -> int:
    parser = argparse.ArgumentParser(description="Offline MCP configuration security checks")
    parser.add_argument("config", type=Path)
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args()
    findings = scan_file(args.config)
    if args.as_json:
        print(json.dumps([item.to_dict() for item in findings], indent=2))
    else:
        print(f"MCPWatchtower {__version__} — {args.config}")
        for item in findings:
            server = f" [{item.server}]" if item.server else ""
            print(
                f"{item.severity.upper():8} {item.rule_id}{server}: {item.title} — {item.message}"
            )
        print(f"\n{len(findings)} finding(s); static analysis only, no server executed.")
    return 1 if any(item.severity in {"high", "critical"} for item in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
