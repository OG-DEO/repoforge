import os
import fnmatch
import subprocess

def audit_repository():
    issues = []

    # Check for README
    if not os.path.exists("README.md"):
        issues.append("Missing README.md")

    # Check for LICENSE
    if not os.path.exists("LICENSE"):
        issues.append("Missing LICENSE")

    # Check for .gitignore
    if not os.path.exists(".gitignore"):
        issues.append("Missing .gitignore")

    # Check for possible secret files
    secret_files = ["*.env", "*.key", "*.secret"]
    for pattern in secret_files:
        if any(os.path.isfile(f) for f in os.listdir('.') if fnmatch.fnmatch(f, pattern)):
            issues.append(f"Possible secret file found: {pattern}")

    # Check for runtime folders
    runtime_folders = [".venv", "build", "dist"]
    for folder in runtime_folders:
        if os.path.isdir(folder):
            issues.append(f"Runtime folder found: {folder}")

    # Check for uncommitted git changes
    try:
        result = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
        if result.stdout.strip():
            issues.append("Uncommitted git changes detected")
    except FileNotFoundError:
        issues.append("Git not found or repository not initialized")

    # Report findings
    if issues:
        print("Repository audit completed with the following issues:")
        for issue in issues:
            print(f"- {issue}")
    else:
        print("Repository is ready for GitHub!")
