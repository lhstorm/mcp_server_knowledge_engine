import json

import pytest
from conftest import write_pdf

from mcp_knowledge_engine.cli import main


def claude_config(capsys, *args):
    main(["claude-config", *args])
    return json.loads(capsys.readouterr().out)["mcpServers"]["knowledge-engine"]


def test_claude_config_uses_uvx_by_default(root, capsys):
    entry = claude_config(capsys, "--root", str(root))

    assert entry == {"command": "uvx", "args": ["mcp-knowledge-engine", "--root", str(root.resolve())]}


def test_claude_config_from_git(root, capsys):
    entry = claude_config(capsys, "--root", str(root), "--from-git")

    assert entry["args"][:2] == ["--from", "git+https://github.com/lhstorm/mcp_server_knowledge_engine"]


def test_claude_config_for_docker_mounts_root_read_only(root, capsys):
    entry = claude_config(capsys, "--root", str(root), "--docker")

    assert entry["command"] == "docker"
    assert f"{root.resolve()}:/knowledge:ro" in entry["args"]
    assert entry["args"][-1] == "mcp-knowledge-engine"


def test_root_can_come_from_the_environment(root, capsys, monkeypatch):
    monkeypatch.setenv("KNOWLEDGE_ROOT", str(root))

    assert claude_config(capsys)["args"][-1] == str(root.resolve())


def test_missing_root_is_a_clear_error(monkeypatch):
    monkeypatch.delenv("KNOWLEDGE_ROOT", raising=False)

    with pytest.raises(SystemExit, match="set --root"):
        main(["claude-config"])


def test_index_command_prints_a_summary(root, tmp_path, capsys):
    write_pdf(root / "legal" / "nda.pdf", ["one", "two"])
    (root / "legal" / "broken.pdf").write_bytes(b"junk")

    main(["index", "--root", str(root), "--cache-dir", str(tmp_path / "cache")])

    out = capsys.readouterr().out
    assert "legal: 1 documents, 2 pages, 1 skipped" in out
    assert "broken.pdf: Could not read PDF" in out


def test_invalid_number_in_environment_is_reported(root, tmp_path, monkeypatch):
    monkeypatch.setenv("KNOWLEDGE_MAX_RESULTS", "lots")

    with pytest.raises(SystemExit, match="KNOWLEDGE_MAX_RESULTS has an invalid value"):
        main(["index", "--root", str(root), "--cache-dir", str(tmp_path / "cache")])
