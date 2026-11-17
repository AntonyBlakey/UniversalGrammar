"""Read and damage a research-artifact store for the resumability transcript.

Usage: ``python scripts/transcript_store.py COMMAND DATA_DIR [ARGUMENT]``.

- ``listing``: print one line per stored artifact, as ``name key``.
- ``records``: print each distinct shape of dependency record, by artifact name and stage.
- ``corrupt``: flip one byte in the analysis payload of one analysis of the latest run.
- ``interpretation ITEM_KEY``: print an interpretation id from an analysis of another book.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

from urg import analysis
from urg.store import ArtifactStore, InterruptedWrite, StoredArtifact


def all_artifacts(store: ArtifactStore) -> list[StoredArtifact]:
    found: list[StoredArtifact] = []
    for directory in sorted((store.root / "artifacts").glob("*/*")):
        if directory.is_dir():
            found.append(store.load(directory.parent.name, directory.name))
    return found


def listing(store: ArtifactStore) -> None:
    """Print each stored artifact by directory. Mark each one that the store rejects."""
    for directory in sorted((store.root / "artifacts").glob("*/*")):
        if not directory.is_dir():
            continue
        try:
            store.load(directory.parent.name, directory.name)
        except InterruptedWrite:
            print(directory.parent.name, directory.name, "rejected")
        else:
            print(directory.parent.name, directory.name)


def records(store: ArtifactStore) -> None:
    shapes: Counter[str] = Counter()
    for artifact in all_artifacts(store):
        dependency = artifact.record.dependency
        roles = Counter(i.role for i in dependency.inputs)
        shape = (
            f"{dependency.artifact} (stage {dependency.stage}, "
            f"schema {dependency.schema_version})\n"
            f"    code: {dependency.code_version.split(' source-sha256:')[0]} + source hash\n"
            f"    configuration: {', '.join(sorted(dependency.configuration))}\n"
            f"    inputs: {', '.join(f'{r} x{n}' for r, n in sorted(roles.items()))}"
        )
        shapes[shape] += 1
    for shape, count in sorted(shapes.items()):
        print(f"{shape}\n    artifacts with this shape: {count}")


def latest_analyses(store: ArtifactStore) -> list[StoredArtifact]:
    """Return the proposed analyses that the latest analysis run names."""
    run_key = store.latest_key(analysis.RUN_REPORT)
    assert run_key is not None, "no analysis run"
    text = "".join(
        p.read_text(errors="replace")
        for p in store.directory_for(analysis.RUN_REPORT, run_key).iterdir()
    )
    return [
        a
        for a in all_artifacts(store)
        if a.record.dependency.artifact == analysis.ANALYSIS
        and a.record.dependency.stage == analysis.STAGE
        and a.record.key in text
    ]


def corrupt(store: ArtifactStore) -> None:
    victim = latest_analyses(store)[0]
    item_key = json.loads(victim.read_bytes(analysis.RECORD_FILE))["source"]["item_key"]
    path = store.directory_for(analysis.ANALYSIS, victim.record.key) / analysis.RECORD_FILE
    data = bytearray(path.read_bytes())
    data[len(data) // 2] ^= 0x01
    path.write_bytes(bytes(data))
    print(f"flipped one byte of {analysis.ANALYSIS}/{victim.record.key} (book {item_key})")


def interpretation(store: ArtifactStore, exclude: str) -> None:
    for artifact in latest_analyses(store):
        record = json.loads(artifact.read_bytes(analysis.RECORD_FILE))
        if record["source"]["item_key"] != exclude:
            print(record["interpretations"][0]["id"])
            return
    raise SystemExit(f"no analysis of a book other than {exclude}")


def main(argv: list[str]) -> None:
    command, data_dir, *rest = argv
    store = ArtifactStore(Path(data_dir))
    if command == "listing":
        listing(store)
    elif command == "records":
        records(store)
    elif command == "corrupt":
        corrupt(store)
    elif command == "interpretation":
        interpretation(store, rest[0])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
