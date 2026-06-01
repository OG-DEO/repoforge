import click

import repo_forge.auditor as auditor

@click.group()
def cli():
    pass

@cli.command()
@click.argument('path', default='.')
def audit(path):
    issues = auditor.audit_repository(path)
    for issue in issues:
        print(f"- {issue}")
    raise SystemExit(1 if issues else 0)

@cli.command()
@click.argument('path', default='.')
def secrets(path):
    issues = auditor.check_secrets(path)
    for issue in issues:
        print(f"- {issue}")
    raise SystemExit(1 if issues else 0)

@cli.command()
@click.argument('path', default='.')
def health(path):
    issues = auditor.check_health(path)
    for issue in issues:
        print(f"- {issue}")
    raise SystemExit(1 if issues else 0)

if __name__ == "__main__":
    cli()
