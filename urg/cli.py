"""The ``urg`` command line."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer

from urg.errors import UrgError
from urg.manifest import run_import
from urg.store import ArtifactStore

app = typer.Typer(no_args_is_help=True, add_completion=False)


@app.callback()
def main() -> None:
    """Run the stages of the URG pipeline."""


@app.command("catalogue-manifest")
def catalogue_manifest(
    rdf: Annotated[Path, typer.Option(help="The Zotero RDF export.")],
    zotero_dir: Annotated[Path, typer.Option(help="The Zotero data directory.")],
    data_dir: Annotated[Path, typer.Option(help="The research-artifact store.")] = Path("data"),
) -> None:
    """Import the Zotero catalogue and write the source manifest."""
    try:
        result = run_import(rdf, zotero_dir.expanduser(), ArtifactStore(data_dir))
    except UrgError as e:
        typer.echo(f"error: {e}", err=True)
        raise typer.Exit(1) from e
    typer.echo(
        "reused the stored research artifacts" if result.reused else "wrote new research artifacts"
    )
    for artifact in (result.export_snapshot, result.source_manifest, result.alias_table):
        typer.echo(f"{artifact.record.dependency.artifact}: {artifact.directory}")
    manifest = result.source_manifest
    typer.echo(f"summary: {manifest.path('summary.md')}")
