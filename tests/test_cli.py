import json
from pathlib import Path
from unittest.mock import patch

import click.testing
import pytest

from repo_forge.auditor import Issue, audit_repository, check_secrets, check_health
from repo_forge.cli import cli


@pytest.fixture
def runner():
    return click.testing.CliRunner()


def test_audit_command(runner, tmp_path):
    with patch("repo_forge.auditor.audit_repository", return_value=["Missing README.md"]) as mock_audit:
        result = runner.invoke(cli, ["audit", str(tmp_path)])
        assert result.exit_code == 1
        assert "Missing README.md" in result.output
        mock_audit.assert_called_once_with(str(tmp_path))


def test_secrets_command(runner, tmp_path):
    with patch("repo_forge.auditor.check_secrets", return_value=["Possible secret file found: .env"]) as mock_secrets:
        result = runner.invoke(cli, ["secrets", str(tmp_path)])
        assert result.exit_code == 1
        assert "Possible secret file found: .env" in result.output
        mock_secrets.assert_called_once_with(str(tmp_path))


def test_health_command(runner, tmp_path):
    with patch("repo_forge.auditor.check_health", return_value=["Missing LICENSE"]) as mock_health:
        result = runner.invoke(cli, ["health", str(tmp_path)])
        assert result.exit_code == 1
        assert "Missing LICENSE" in result.output
        mock_health.assert_called_once_with(str(tmp_path))


def test_audit_json_format(runner, tmp_path):
    issue = Issue("Possible secret file found: .env", "HIGH")

    with patch("repo_forge.auditor.audit_repository", return_value=[issue]):
        result = runner.invoke(cli, ["audit", "--format", "json", str(tmp_path)])

    report = json.loads(result.output)
    assert result.exit_code == 1
    assert report["issues"] == [
        {"message": "Possible secret file found: .env", "severity": "HIGH"}
    ]
    assert report["summary"] == {"issue_count": 1, "high_count": 1}


def test_audit_low_severity_exits_success(runner, tmp_path):
    with patch("repo_forge.auditor.audit_repository", return_value=[Issue("Missing LICENSE", "LOW")]):
        result = runner.invoke(cli, ["audit", str(tmp_path)])

    assert result.exit_code == 0
    assert "Missing LICENSE" in result.output
