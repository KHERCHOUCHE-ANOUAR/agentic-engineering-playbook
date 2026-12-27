"""The hooks are guardrails — so they get tests like any other code."""

import json
import os
import subprocess
from pathlib import Path

import pytest

HOOKS = Path(__file__).resolve().parents[1] / "claude" / "hooks"


def run(hook: str, payload: dict, cwd: Path | None = None, env: dict | None = None) -> int:
    return subprocess.run(
        [str(HOOKS / hook)], input=json.dumps(payload), text=True, capture_output=True,
        cwd=cwd, env={**os.environ, **(env or {})},
    ).returncode


@pytest.mark.parametrize("cmd", [
    "cd infra/live/prod && terragrunt apply",
    "terraform apply -var env=prod",
    "terraform destroy",
    "git push --force origin feature",
    "git push origin main",
    "kubectl delete namespace payments",
    "rm -rf ~",
    "cat .env",
])
def test_guard_bash_blocks(cmd):
    assert run("guard-bash.py", {"tool_input": {"command": cmd}}) == 2


@pytest.mark.parametrize("cmd", [
    "uv run pytest",
    "cd infra/live/dev && terragrunt plan",
    "git push --force-with-lease origin feature",
    "git push origin feature/x",
    "kubectl get pods -A",
    "rm -rf build/",
    "cat .env.example",
])
def test_guard_bash_allows(cmd):
    assert run("guard-bash.py", {"tool_input": {"command": cmd}}) == 0


@pytest.mark.parametrize("path,code", [
    ("/repo/.env", 2), ("/repo/.env.production", 2), ("/repo/.env.example", 0),
    ("/repo/infra/terraform.tfstate", 2), ("/repo/apps/api/uv.lock", 2),
    ("/repo/apps/web/pnpm-lock.yaml", 2), ("/repo/src/app.py", 0),
])
def test_guard_files(path, code):
    assert run("guard-files.py", {"tool_input": {"file_path": path}}) == code


@pytest.mark.parametrize("prompt,code", [
    ("my key is sk-ant-api03-" + "x" * 40, 2),
    ("token ghp_" + "a" * 36, 2),
    ("-----BEGIN RSA PRIVATE KEY-----", 2),
    ("please refactor the booking node", 0),
])
def test_guard_prompt_secrets(prompt, code):
    assert run("guard-prompt-secrets.py", {"prompt": prompt}) == code


def _repo(tmp_path: Path, gate: str) -> Path:
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / ".claude").mkdir()
    (tmp_path / ".claude" / "quality-gate").write_text(gate)
    (tmp_path / "file.txt").write_text("changed")
    return tmp_path


def test_quality_gate_blocks_on_failure(tmp_path):
    repo = _repo(tmp_path, "exit 1")
    assert run("quality-gate.sh", {}, cwd=repo, env={"CLAUDE_PROJECT_DIR": str(repo)}) == 2


def test_quality_gate_passes(tmp_path):
    repo = _repo(tmp_path, "true")
    assert run("quality-gate.sh", {}, cwd=repo, env={"CLAUDE_PROJECT_DIR": str(repo)}) == 0


def test_quality_gate_never_loops(tmp_path):
    repo = _repo(tmp_path, "exit 1")
    payload = {"stop_hook_active": True}
    assert run("quality-gate.sh", payload, cwd=repo, env={"CLAUDE_PROJECT_DIR": str(repo)}) == 0


def test_settings_reference_existing_hooks():
    settings = json.loads((HOOKS.parent / "settings.json").read_text())
    for groups in settings["hooks"].values():
        for g in groups:
            for h in g["hooks"]:
                name = h["command"].rsplit("/", 1)[-1].strip('"')
                assert (HOOKS / name).exists(), name


def test_skills_have_frontmatter():
    for skill in (HOOKS.parent / "skills").glob("*/SKILL.md"):
        head = skill.read_text().split("---")[1]
        assert "name:" in head and "description:" in head, skill
