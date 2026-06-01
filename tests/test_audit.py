import pytest
from unittest.mock import patch, mock_open

from audit import audit_repository

def test_audit_repository():
    with patch('os.path.exists', return_value=False), \
         patch('subprocess.run', return_value=mock_open(read_data='').return_value):
        issues = audit.audit_repository()
        assert "Missing README.md" in issues
        assert "Missing LICENSE" in issues
        assert "Missing .gitignore" in issues

    with patch('os.path.exists', side_effect=[True, True, True]), \
         patch('subprocess.run', return_value=mock_open(read_data=' M somefile.txt').return_value):
        issues = audit.audit_repository()
        assert "Uncommitted git changes detected" in issues
