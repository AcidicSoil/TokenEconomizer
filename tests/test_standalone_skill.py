"""Exercise the independent skill against the native CLI and installer."""

import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

import pytest

from tests.test_corpus_import import _archive, _insert, _mapping
from tokeneconomizer.plugin import cli

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/tokeneconomizer/SKILL.md"
INSTALL = ROOT / "scripts/install_agent_skill.py"


def install(*roots):
    args = [sys.executable, str(INSTALL)]
    for root in roots:
        args.extend(["--skills-dir", str(root)])
    return subprocess.run(args, capture_output=True, text=True, timeout=20)


@pytest.mark.skipif(sys.platform == "win32", reason="WSL/POSIX skill installer")
def test_install_is_idempotent_and_preserves_conflicts(tmp_path):
    shared, claude = tmp_path / "shared", tmp_path / "claude"
    assert install(shared, claude).returncode == 0
    for root in (shared, claude):
        link = root / "tokeneconomizer"
        assert link.is_symlink()
        assert (link / "SKILL.md").read_bytes() == SKILL.read_bytes()
    assert install(shared, claude).returncode == 0
    blocked = tmp_path / "blocked"
    existing = blocked / "tokeneconomizer"
    existing.mkdir(parents=True)
    (existing / "SKILL.md").write_text("local skill", encoding="utf-8")
    untouched = tmp_path / "untouched"
    assert install(untouched, blocked).returncode != 0
    assert not (untouched / "tokeneconomizer").exists()
    assert (existing / "SKILL.md").read_text(encoding="utf-8") == "local skill"


@pytest.mark.parametrize("host", ["claude", "codex", "copilot", "pi", "opencode"])
def test_skill_commands_use_real_cli_and_isolated_state(tmp_path, monkeypatch, capsys, host):
    state = tmp_path / "state"
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    monkeypatch.setenv("TOKENECONOMIZER_HOME", str(state))
    for key, value in {
        "TE_MICROSKILLS": "envfacts", "TE_TOOLPRUNE": "propose",
        "TE_LOOPGUARD": "off", "TE_HISTORY_IMPORT": "off",
        "TE_REPOMAP": "off",
    }.items():
        monkeypatch.setenv(key, value)
    archive_dir = tmp_path / "archive"
    archive_dir.mkdir()
    database, con = _archive(archive_dir)
    _mapping(archive_dir)
    for n in (1, 2, 3, 4):
        _insert(con, "project-x", n)
    con.commit()
    con.close()
    original = database.read_bytes()
    assert cli.main(["corpus", "import", "--database", str(database),
                     "--data-root", str(archive_dir), "--project", "project-x"]) == 0
    capsys.readouterr()
    skill = SKILL.read_text(encoding="utf-8")
    commands = re.findall(r'"\$TE" ([^`\n]+)', skill)
    variables = {"$REPO": str(repo), "$HOST": host, "$PROJECT_ID": "project-x",
                 "$QUERY": "pytest", "$DB": str(database)}
    assert commands
    seen = set()
    snapshots = {}
    read_actions = {
        "repos": {"list"}, "status": {None}, "microskills": {"show"},
        "toolprune": {"show"}, "config": {"show"}, "repomap": {"show"},
        "history": {"status"}, "corpus": {"status", "inspect", "context", "workflows", "workflow"},
    }
    for command in commands:
        args = [variables.get(a, a) for a in shlex.split(command)]
        parsed = cli.build_parser().parse_args(args)
        seen.add(parsed.cmd)
        assert getattr(parsed, "action", None) in read_actions[parsed.cmd], command
        if parsed.cmd == "corpus" and parsed.action == "workflow":
            assert parsed.workflow_action == "search", command
        code = cli.main(args)
        output = capsys.readouterr().out
        if parsed.cmd == "toolprune" and host in ("pi", "opencode"):
            assert code == 1 and "not available" in output
            continue
        assert code == 0, command
        if parsed.cmd == "corpus" and parsed.action in ("status", "inspect"):
            snapshots[parsed.action] = json.loads(output)["journal"]
        if parsed.cmd == "corpus" and parsed.workflow_action == "search":
            assert json.loads(output)["workflows"] == []
        if parsed.cmd == "corpus" and parsed.action == "context":
            assert "pytest" in output and "conversation=" in output
    assert {"repos", "status", "microskills", "toolprune", "config", "repomap",
            "history", "corpus"} <= seen
    assert snapshots["status"] == snapshots["inspect"]
    assert cli.main(["--cwd", str(repo), "--host", host, "status", "--json"]) == 0
    status = json.loads(capsys.readouterr().out)
    assert status["host"] == host and Path(status["repo_root"]) == repo.resolve()
    assert status["microskills"]["profile"] == "envfacts"
    assert status["loopguard"]["mode"] == "off"
    assert cli.main(["corpus", "status", "--project", "not-imported"]) == 0
    assert json.loads(capsys.readouterr().out)["state"] == "not_imported"
    assert cli.main(["corpus", "context", "--project", "not-imported"]) == 1
    assert "no corpus import" in capsys.readouterr().err
    assert database.read_bytes() == original
    assert not list(state.rglob("config.json"))
    assert not subprocess.check_output(["git", "-C", str(repo), "status", "--porcelain"])
