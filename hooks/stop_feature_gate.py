"""Stop hook: smart-scoped feature gate for lint, typecheck, templates, tests, and docs."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import emit_json, read_stdin_json, resolve_project_root, resolve_tool_cmd, run_cmd

IGNORED_FEATURE_NAMES = {"__init__.py", "conftest.py", "manage.py", "asgi.py", "wsgi.py"}


def _changed_files(project_root: Path) -> list[str]:
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain", "-uall"],
            cwd=str(project_root),
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return []
    if proc.returncode != 0 or not proc.stdout:
        return []
    paths: list[str] = []
    for line in proc.stdout.splitlines():
        if len(line) < 4:
            continue
        raw_path = line[3:].strip().strip('"')
        if " -> " in raw_path:
            raw_path = raw_path.split(" -> ", 1)[1].strip().strip('"')
        paths.append(raw_path.replace("\\", "/"))
    return paths


def _is_feature_source(rel_path: str) -> bool:
    if not rel_path.endswith(".py"):
        return False
    parts = Path(rel_path).parts
    if not parts:
        return False
    if parts[0] not in {"apps", "src"}:
        return False
    if "migrations" in parts or "settings" in parts:
        return False
    return Path(rel_path).name not in IGNORED_FEATURE_NAMES


def main() -> None:
    payload = read_stdin_json()

    if payload.get("continuationActive"):
        emit_json({})
        return

    reason = payload.get("terminationReason")
    if reason not in (None, "", "NO_TOOL_CALL"):
        emit_json({})
        return

    project_root = resolve_project_root(payload)
    if project_root is None:
        emit_json({})
        return

    changed = _changed_files(project_root)
    if not changed:
        emit_json({})
        return

    py_changed = [p for p in changed if p.endswith(".py")]
    html_changed = [p for p in changed if p.endswith(".html") and "templates" in Path(p).parts]
    if not py_changed and not html_changed:
        emit_json({})
        return

    blockers: list[str] = []
    pyproject_text = (project_root / "pyproject.toml").read_text(encoding="utf-8", errors="ignore")

    if py_changed:
        ruff = resolve_tool_cmd(project_root, "ruff")
        if ruff:
            rc_c, out_c = run_cmd([*ruff, "check", "."], project_root)
            if rc_c > 0:
                blockers.append(f"- `ruff check .` failed:\n{out_c[:800]}")
            rc_f, out_f = run_cmd([*ruff, "format", "--check", "."], project_root)
            if rc_f > 0:
                blockers.append(f"- `ruff format --check .` failed:\n{out_f[:400]}")

        ty_cmd = resolve_tool_cmd(project_root, "ty", allow_uvx=("ty" in pyproject_text))
        if ty_cmd:
            rc_t, out_t = run_cmd([*ty_cmd, "check"], project_root, timeout=20)
            if rc_t > 0:
                blockers.append(f"- `ty check` failed:\n{out_t[:800]}")

    if html_changed and ("djlint" in pyproject_text or resolve_tool_cmd(project_root, "djlint", allow_uvx=False)):
        djlint = resolve_tool_cmd(project_root, "djlint", allow_uvx=True)
        if djlint:
            rc_d, out_d = run_cmd([*djlint, *html_changed, "--lint", "--profile=django"], project_root)
            if rc_d > 0:
                blockers.append(f"- `djlint` failed:\n{out_d[:800]}")

    feature_files = [p for p in changed if _is_feature_source(p)]
    if feature_files:
        tests_touched = any(
            "tests" in Path(p).parts or Path(p).name.startswith("test_") or Path(p).name == "tests.py"
            for p in changed
        )
        docs_touched = any(
            Path(p).parts[0] == "docs" or Path(p).name in {"README.md", "CHANGELOG.md", "mkdocs.yml"}
            for p in changed
        )
        if not tests_touched:
            blockers.append(
                "- Feature code changed (`"
                + ", ".join(feature_files[:3])
                + "`) without any `tests/` updates — verify behavior-first `pytest` coverage (no coverage theater)."
            )
        if not docs_touched and (project_root / "mkdocs.yml").is_file():
            blockers.append(
                "- `mkdocs.yml` is present and feature code changed without any `docs/` update — update the relevant Diataxis doc page (and Mermaid diagram if flows changed)."
            )

    if blockers:
        emit_json(
            {
                "decision": "continue",
                "reason": "Python Web Stack feature gate found items to address before finishing:\n"
                + "\n".join(blockers),
            }
        )
        return

    emit_json({})


if __name__ == "__main__":
    main()
