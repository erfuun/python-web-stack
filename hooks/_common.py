"""Shared helpers for python-web-stack Antigravity lifecycle hooks."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def read_stdin_json() -> dict[str, Any]:
    """Read JSON payload from stdin, returning an empty dict on malformed input."""
    raw = sys.stdin.read().strip()
    if not raw:
        return {}
    try:
        data = json.loads(raw)
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {}


def emit_json(payload: dict[str, Any]) -> None:
    """Write a compact JSON object to stdout."""
    sys.stdout.write(json.dumps(payload, ensure_ascii=False))
    sys.stdout.flush()


def find_project_root(start: Path | None) -> Path | None:
    """Walk upward from start looking for pyproject.toml."""
    if start is None:
        return None
    cur = start if start.is_dir() else start.parent
    for candidate in (cur, *cur.parents):
        if (candidate / "pyproject.toml").is_file():
            return candidate
    return None


def resolve_project_root(payload: dict[str, Any], file_path: Path | None = None) -> Path | None:
    """Resolve the active Python project root from file path, cwd, or workspacePaths."""
    if file_path is not None:
        found = find_project_root(file_path)
        if found is not None:
            return found
    cwd_raw = payload.get("cwd")
    if isinstance(cwd_raw, str) and cwd_raw:
        found = find_project_root(Path(cwd_raw))
        if found is not None:
            return found
    for ws in payload.get("workspacePaths") or []:
        if isinstance(ws, str) and ws:
            found = find_project_root(Path(ws))
            if found is not None:
                return found
    return None


def resolve_tool_cmd(project_root: Path, tool: str, allow_uvx: bool = True) -> list[str] | None:
    """Resolve a CLI tool preferring project .venv, then PATH, then uvx."""
    venv_bin = project_root / ".venv" / ("Scripts" if os.name == "nt" else "bin")
    exe_name = f"{tool}.exe" if os.name == "nt" else tool
    venv_tool = venv_bin / exe_name
    if venv_tool.is_file():
        return [str(venv_tool)]

    global_tool = shutil.which(tool)
    if global_tool:
        return [global_tool]

    if allow_uvx:
        uvx = shutil.which("uvx")
        if uvx:
            return [uvx, tool]
    return None


def run_cmd(cmd: list[str], cwd: Path, timeout: int = 12) -> tuple[int, str]:
    """Run a command capturing combined stdout/stderr safely."""
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        out = "\n".join(part.strip() for part in (proc.stdout, proc.stderr) if part.strip())
        return proc.returncode, out
    except (OSError, subprocess.TimeoutExpired) as exc:
        return -1, str(exc)
