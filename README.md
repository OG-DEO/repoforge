# RepoForge

RepoForge is a minimal Python CLI tool to audit a repository for GitHub readiness.

## Features
- Checks for missing README, LICENSE, and .gitignore files.
- Detects possible secret files.
- Identifies runtime folders.
- Reports uncommitted git changes.

## Usage
1. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the audit commands:
   ```bash
   repoforge audit .
   repoforge secrets .
   repoforge health .
   ```
