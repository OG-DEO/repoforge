from audit import audit_repository
from utils import get_factorial

def main():
    print("RepoForge: Auditing repository for GitHub readiness.")
    audit_repository()

if __name__ == "__main__":
    main()
