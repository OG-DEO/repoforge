import click

from repo_forge.auditor import audit_repository, check_secrets, check_health

@click.group()
def cli():
    pass

@cli.command()
@click.argument('path', default='.')
def audit(path):
    issues = audit_repository(path)
    for issue in issues:
        print(f"- {issue}")
    raise SystemExit(1 if issues else 0)

@cli.command()
@click.argument('path', default='.')
def secrets(path):
    issues = check_secrets(path)
    for issue in issues:
        print(f"- {issue}")
    raise SystemExit(1 if issues else 0)

@cli.command()
@click.argument('path', default='.')
def health(path):
    issues = check_health(path)
    for issue in issues:
        print(f"- {issue}")
    raise SystemExit(1 if issues else 0)

if __name__ == "__main__":
    cli()
