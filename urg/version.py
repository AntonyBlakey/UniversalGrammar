"""The code version that every dependency record names."""

from __future__ import annotations

import hashlib
from functools import cache
from importlib.metadata import version
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent


@cache
def code_version() -> str:
    """Return the package version and the SHA-256 of every Python source file in the package.

    The source digest changes whenever the code changes, with or without a commit. A stage
    therefore never reuses a research artifact that older code produced.
    """
    digest = hashlib.sha256()
    for source in sorted(PACKAGE_DIR.rglob("*.py")):
        digest.update(source.relative_to(PACKAGE_DIR).as_posix().encode())
        digest.update(b"\0")
        digest.update(source.read_bytes())
        digest.update(b"\0")
    return f"urg {version('urg')} source-sha256:{digest.hexdigest()}"
