from pathlib import Path
from unittest.mock import Mock, patch

import pytest
from click.testing import CliRunner

from repo_forge.cli import cli


def test_audit_command(tmp_path: Path):
    fake_git = Mock()
    fake_git.stdout = ""

    with patch("repo_forge.auditor.audit_repository", return_value=["Missing README.md"]):
        runner = CliRunner()
        result = runner.invoke(cli, ["audit", str(tmp_path)])

    assert result.exit_code == 1
    assert "Missing README.md" in result.output

def test_secrets_command(tmp_path: Path):
    with patch("repo_forge.auditor.check_secrets", return_value=["Possible secret file found: .env"]):
        runner = CliRunner()
        result = runner.invoke(cli, ["secrets", str(tmp_path)])

    assert result.exit_code == 1
    assert "Possible secret file found: .env" in result.output

def test_health_command(tmp_path: Path):
    with patch("repo_forge.auditor.check_health", return_value=["Missing README.md"]):
        runner = CliRunner()
        result = runner.invoke(cli, ["health", str(tmp_path)])

    assert result.exit_code == 1
    assert "Missing README.md" in result.output
