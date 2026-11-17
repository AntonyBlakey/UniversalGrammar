"""The ``urg`` command line."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer

from urg.errors import UrgError
from urg.extraction import latest_extraction, load_config, render_anchor, run_extraction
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


@app.command("chapter-extraction")
def chapter_extraction(
    selection: Annotated[Path, typer.Option(help="The chapter-selection record.")] = Path(
        "docs/probes/chapter-selection.json"
    ),
    data_dir: Annotated[Path, typer.Option(help="The research-artifact store.")] = Path("data"),
    config: Annotated[
        Path | None, typer.Option(help="A JSON file with settings and book_overrides.")
    ] = None,
    book: Annotated[
        list[str] | None, typer.Option(help="Extract only this Zotero item key. Repeatable.")
    ] = None,
) -> None:
    """Extract the selected chapter of each book into the store."""
    try:
        run = run_extraction(
            selection,
            ArtifactStore(data_dir),
            load_config(config) if config else None,
            set(book) if book else None,
        )
    except UrgError as e:
        typer.echo(f"error: {e}", err=True)
        raise typer.Exit(1) from e
    for outcome in run.outcomes:
        if outcome.error is not None:
            typer.echo(f"{outcome.item_key}: failed: {outcome.error}", err=True)
        elif outcome.artifact is not None:
            state = "reused" if outcome.reused else "extracted"
            typer.echo(f"{outcome.item_key}: {state}: {outcome.artifact.directory}")
    typer.echo(f"run report: {run.report.directory}")
    if run.failed:
        raise typer.Exit(1)


@app.command("render-anchor")
def render_anchor_command(
    item_key: Annotated[str, typer.Argument(help="The Zotero item key of the book.")],
    evidence_id: Annotated[str, typer.Argument(help="An evidence or element ID.")],
    output: Annotated[Path, typer.Option(help="The PNG file to write.")],
    data_dir: Annotated[Path, typer.Option(help="The research-artifact store.")] = Path("data"),
    dpi: Annotated[int, typer.Option(help="The render resolution.")] = 150,
) -> None:
    """Render the page region of one anchor from the latest extraction."""
    try:
        artifact = latest_extraction(ArtifactStore(data_dir), item_key)
        output.write_bytes(render_anchor(artifact, evidence_id, dpi))
    except (UrgError, OSError) as e:
        typer.echo(f"error: {e}", err=True)
        raise typer.Exit(1) from e
    typer.echo(f"wrote {output}")
