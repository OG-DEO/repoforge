from .audit import audit_repository

def main():
    print("RepoForge: Auditing repository for GitHub readiness.")
    audit_repository()

if __name__ == "__main__":
    main()
