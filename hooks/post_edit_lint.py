"""PostToolUse hook: fast Ruff and djLint checks on edited Python/Django HTML files."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import emit_json, read_stdin_json, resolve_project_root, resolve_tool_cmd, run_cmd


def _extract_edited_path(payload: dict) -> Path | None:
    tool_call = payload.get("toolCall")
    if not isinstance(tool_call, dict):
        return None
    args = tool_call.get("args")
    if not isinstance(args, dict):
        return None
    for key in ("Path", "TargetFile", "target_file", "path", "file_path"):
        val = args.get(key)
        if isinstance(val, str) and val.strip():
            return Path(val)
    return None


def main() -> None:
    payload = read_stdin_json()
    if payload.get("error"):
        emit_json({})
        return

    edited = _extract_edited_path(payload)
    if edited is None or not edited.is_file():
        emit_json({})
        return

    suffix = edited.suffix.lower()
    if suffix not in {".py", ".html"}:
        emit_json({})
        return

    project_root = resolve_project_root(payload, edited)
    if project_root is None:
        emit_json({})
        return

    issues: list[str] = []

    if suffix == ".py":
        ruff = resolve_tool_cmd(project_root, "ruff")
        if ruff:
            rc_check, out_check = run_cmd([*ruff, "check", "--no-fix", str(edited)], project_root)
            if rc_check > 0 and out_check:
                issues.append(f"[ruff check]\n{out_check}")
            rc_fmt, out_fmt = run_cmd([*ruff, "format", "--check", str(edited)], project_root)
            if rc_fmt > 0 and out_fmt:
                issues.append(f"[ruff format --check]\n{out_fmt}")

    elif suffix == ".html":
        pyproject_text = (project_root / "pyproject.toml").read_text(encoding="utf-8", errors="ignore")
        is_django_template = "templates" in edited.parts or "djlint" in pyproject_text
        if is_django_template:
            djlint = resolve_tool_cmd(project_root, "djlint", allow_uvx=("djlint" in pyproject_text))
            if djlint:
                rc_dj, out_dj = run_cmd(
                    [*djlint, str(edited), "--lint", "--profile=django"],
                    project_root,
                )
                if rc_dj > 0 and out_dj:
                    issues.append(f"[djlint]\n{out_dj}")

    if issues:
        try:
            rel = edited.relative_to(project_root)
        except ValueError:
            rel = edited
        msg = (
            f"File `{rel}` was saved, but python-web-stack lint checks reported issues:\n\n"
            + "\n\n".join(issues[:2])
            + "\n\nFix these lint/formatting issues before moving on."
        )
        emit_json({"overwriteResult": msg})
        return

    emit_json({})


if __name__ == "__main__":
    main()
