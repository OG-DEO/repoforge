import fnmatch
import os
import subprocess
from pathlib import Path


def audit_repository(path="."):
    repo_path = Path(path)
    issues = []

    if not (repo_path / "README.md").exists():
        issues.append("Missing README.md")

    if not (repo_path / "LICENSE").exists():
        issues.append("Missing LICENSE")

    if not (repo_path / ".gitignore").exists():
        issues.append("Missing .gitignore")

    for item in repo_path.iterdir():
        if item.is_file() and any(fnmatch.fnmatch(item.name, p) for p in ["*.env", "*.key", "*.secret"]):
            issues.append(f"Possible secret file found: {item.name}")

    for folder in [".venv", "build", "dist"]:
        if (repo_path / folder).is_dir():
            issues.append(f"Runtime folder found: {folder}")

    result = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=repo_path,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.stdout.strip():
        issues.append("Uncommitted git changes detected")

    return issues


def main():
    issues = audit_repository(os.getcwd())
    for issue in issues:
        print(f"- {issue}")
    raise SystemExit(1 if issues else 0)


if __name__ == "__main__":
    main()
