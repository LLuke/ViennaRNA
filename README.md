# biomni-vienna-rna

uv-managed ViennaRNA binding for Biomni.

| | |
|---|---|
| **Upstream project** | ViennaRNA — https://github.com/ViennaRNA/ViennaRNA |
| **Upstream distribution** | `ViennaRNA` on PyPI (2.8.0 at the time of this port) |
| **Provides module** | `RNA` (the ViennaRNA Python bindings) |
| **Upstream license** | GPL — ViennaRNA's `COPYING` (copied here) is the GNU GPL text |
| **This wrapper's license** | Apache-2.0 — it contains **no upstream code**, only a re-export |
| **Reference env pin** | `viennarna==2.7.0` (conda-forge, `biomni_env/fixed_env.yml`) |

## Why this is a separate subproject

ViennaRNA is GPL-licensed while Biomni is Apache-2.0. Keeping the binding in
its own subproject keeps the licence boundary explicit: Biomni depends on the
wrapper, the wrapper depends on the GPL upstream.

The wrapper itself ships **no ViennaRNA source** — `biomni_vienna_rna` only
`import RNA` from the installed `ViennaRNA` distribution and re-exports it.
The GPL text is included as `COPYING` so the terms of the upstream binary
distribution that ships inside the environment are present in the repository.
Note that the upstream `COPYING` is ViennaRNA's own permissive "Disclaimer and
Copyright" notice for the *library*, while the ViennaRNA *project* is
distributed under the GPL; check the upstream repository if the distinction
matters for your redistribution.

## What the port changes

Nothing functional. The upstream PyPI distribution already publishes
`macosx_11_0_arm64` wheels for CPython 3.11/3.12, so no source patch is
needed — only the switch from the conda-forge build to the PyPI build and a
pinned version range (`>=2.7,<3`) so the module keeps working alongside
NumPy 2.

The wrapper re-exports `RNA` and adds a `fold()` convenience wrapper plus a
resolved `__version__`.

## Install

This subproject is an independent uv project: it has its own `pyproject.toml`,
its own `uv.lock` (checked in alongside the source) and its own `.venv`.

Standalone:

```bash
cd subprojects/vienna-rna
uv sync --frozen      # reproduce the checked-in uv.lock exactly
uv run python -c "import RNA; print(RNA.fold('GGGAAACCC'))"
```

Into the Biomni environment — the root project declares this subproject as an
editable path source in its `full` extra:

```bash
uv sync --extra full
```

## Verify

```bash
uv run python -c "
from biomni.tool.microbiology import predict_rna_secondary_structure
print(predict_rna_secondary_structure('GGGAAACCCGGGAAACCC')[:200])
"
```
