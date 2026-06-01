import fnmatch
from pathlib import Path


class Issue(str):
    def __new__(cls, message, severity="LOW"):
        issue = str.__new__(cls, message)
        issue.severity = severity.upper()
        return issue


def audit_repository(path="."):
    repo_path = Path(path)
    issues = []

    if not (repo_path / "README.md").exists():
        issues.append(Issue("Missing README.md", "LOW"))

    if not (repo_path / "LICENSE").exists():
        issues.append(Issue("Missing LICENSE", "LOW"))

    if not (repo_path / ".gitignore").exists():
        issues.append(Issue("Missing .gitignore", "LOW"))

    for item in repo_path.iterdir():
        if item.is_dir() and item.name in {".venv", "venv", "build", "dist"}:
            issues.append(Issue(f"Runtime folder found: {item.name}", "LOW"))

    for item in repo_path.rglob("*"):
        if item.is_file():
            if any(fnmatch.fnmatch(item.name, p) for p in ["*.env", "*.key", "*.secret"]):
                issues.append(Issue(f"Possible secret file found: {item.name}", "HIGH"))

    return issues


def check_secrets(path="."):
    repo_path = Path(path)
    issues = []

    for item in repo_path.rglob("*"):
        if item.is_file():
            if any(fnmatch.fnmatch(item.name, p) for p in ["*.env", "*.key", "*.secret"]):
                issues.append(Issue(f"Possible secret file found: {item.name}", "HIGH"))

    return issues


def check_health(path="."):
    repo_path = Path(path)
    issues = []

    if not (repo_path / "README.md").exists():
        issues.append(Issue("Missing README.md", "LOW"))

    if not (repo_path / "LICENSE").exists():
        issues.append(Issue("Missing LICENSE", "LOW"))

    if not (repo_path / ".gitignore").exists():
        issues.append(Issue("Missing .gitignore", "LOW"))

    return issues
