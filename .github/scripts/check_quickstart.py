"""Check the packaged Quick Start without signing in or creating a real run."""

import shlex
from importlib.metadata import metadata
from pathlib import Path

from arga_cli.main import build_parser

description = metadata("arga-cli").get("Description", "")
if description.strip() != Path("README.md").read_text(encoding="utf-8").strip():
    raise SystemExit("The installed wheel's description does not match README.md")

quickstart = description.partition("## Quick Start\n")[2].partition("\n## ")[0]
commands = [shlex.split(line)[1:] for line in quickstart.splitlines() if line.startswith("arga ")]
expected = [
    ["login"],
    ["whoami"],
    ["twin-runs", "catalog"],
    ["twin-runs", "create", "--twins", "$TWIN_NAME", "--wait"],
    ["twin-runs", "status", "$RUN_ID"],
    ["twin-runs", "teardown", "$RUN_ID"],
    ["twin-runs", "status", "$RUN_ID"],
]
if commands != expected:
    raise SystemExit(f"Unexpected Quick Start commands in the installed wheel: {commands}")

parser = build_parser()
for command in commands:
    parser.parse_args(command)
