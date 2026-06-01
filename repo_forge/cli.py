import json

import click

import repo_forge.auditor as auditor


def _severity(issue):
    return getattr(issue, "severity", "HIGH")


def _issue_report(issue):
    return {
        "message": str(issue),
        "severity": _severity(issue),
    }


def _has_high_issue(issues):
    return any(_severity(issue) == "HIGH" for issue in issues)


def _emit_issues(issues, output_format):
    if output_format == "json":
        report = {
            "issues": [_issue_report(issue) for issue in issues],
            "summary": {
                "issue_count": len(issues),
                "high_count": sum(1 for issue in issues if _severity(issue) == "HIGH"),
            },
        }
        click.echo(json.dumps(report))
    else:
        for issue in issues:
            click.echo(f"- {issue}")

    raise click.exceptions.Exit(1 if _has_high_issue(issues) else 0)


@click.group()
def cli():
    pass


@cli.command()
@click.option("--format", "output_format", type=click.Choice(["text", "json"]), default="text")
@click.argument("path", default=".")
def audit(path, output_format):
    _emit_issues(auditor.audit_repository(path), output_format)


@cli.command()
@click.option("--format", "output_format", type=click.Choice(["text", "json"]), default="text")
@click.argument("path", default=".")
def secrets(path, output_format):
    _emit_issues(auditor.check_secrets(path), output_format)


@cli.command()
@click.option("--format", "output_format", type=click.Choice(["text", "json"]), default="text")
@click.argument("path", default=".")
def health(path, output_format):
    _emit_issues(auditor.check_health(path), output_format)


if __name__ == "__main__":
    cli()
