"""ViennaRNA binding for Biomni.

The Biomni tool `biomni.tool.microbiology.predict_rna_secondary_structure`
does ``import RNA`` and calls ``RNA.fold(...)``. That module is provided by
ViennaRNA, which is licensed under the GPL and is therefore kept in its own
subproject rather than folded into the Apache-2.0 Biomni package.

This wrapper exists so the dependency has one auditable place: a pinned
version range, a documented upstream source and a single import surface.
"""

from __future__ import annotations

import RNA

__all__ = ["RNA", "fold", "__version__"]


def fold(sequence: str):
    """Fold an RNA sequence, returning ``(structure, mfe)`` like ``RNA.fold``."""
    return RNA.fold(sequence)


def _upstream_version() -> str:
    for attr in ("__version__", "VERSION"):
        value = getattr(RNA, attr, None)
        if value:
            return str(value)
    try:
        from importlib.metadata import version

        return version("ViennaRNA")
    except Exception:  # pragma: no cover - metadata should exist
        return "unknown"


__version__ = _upstream_version()
