from pathlib import Path
from unittest.mock import Mock, patch

from repo_forge.audit import audit_repository


def test_audit_repository_reports_missing_standard_files(tmp_path: Path):
    fake_git = Mock()
    fake_git.stdout = ""

    with patch("subprocess.run", return_value=fake_git):
        issues = audit_repository(tmp_path)

    assert "Missing README.md" in issues
    assert "Missing LICENSE" in issues
    assert "Missing .gitignore" in issues
