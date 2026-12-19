# Proposal

## Why

The repo still runs on legacy Poetry tooling pinned to `manim ^0.19`, with an undeclared runtime dependency (`requests` is imported but declared nowhere), no tests, no type checking, and docs that advertise a `light_theme` parameter the code does not have. Before republishing to PyPI, the project needs a reproducible, modern uv-based setup that is compatible with the current published ManimCE (0.22.1).

## What Changes

- Raise the Manim dependency floor to `manim>=0.22,<0.30` (0.30.0a1 is an alpha and is excluded) and declare the missing `requests` runtime dependency. Verified against the manim 0.22.1 wheel: every symbol `apply_theme` and `docbuild/manta_directive.py` use (`set_default`, `camera.background_color`, `Table(line_config=…)`, `AnnotationDot`, `AnnularSector`, `ArrowVectorField`, `StreamLines`, `SingleStringMathTex`, `Code`, `MarkupText`, `NumberPlane`, `QUALITIES`, `ManimColor.lighter/darker`) still exists.
- **BREAKING** (packaging): restructure to a modern uv library layout — `src/manim_themes/`, PEP 621 `pyproject.toml`, modern PEP 517 build backend, version bumped 0.1.3 → 0.2.0.
- Remove all Poetry artifacts (`poetry.lock`, `poetry.toml`, `[tool.poetry]` sections). Encode every first-party dependency (runtime + dev/docs tooling) in `pyproject.toml` dependency groups so pyproject becomes the single source of truth; regenerate `uv.lock` and `requirements.txt` via `uv export`. Note: `uv export` does not emit sha256 hashes the way the old Poetry export did — Read the Docs does not require them.
- Add tool configuration: `ruff` (line-length 88), `pyrefly` type checking, `pytest` + `pytest-cov` coverage.
- Fix `m.NumberPlane().set_default(...)` → class-level `m.NumberPlane.set_default(...)` (same effect, no throwaway instance).
- Create the first `tests/` suite: pure derivation tests, `apply_theme` against a stub scene with a real `manim` import (no rendering), and download/cache paths with mocked `requests`. No real network calls, no full Manim renders (AGENTS.md §3.5/§6.1/§6.2).
- Add theme-name validation before URL construction (reject path separators, parent-directory references, and URL control characters; allowlist only the upstream host). Mandated by AGENTS.md §1.2 but not implemented today — theme names are interpolated raw into the GitHub URL.
- Docs drift fix (user decision (a)): remove `light_theme=True` from the README example and AGENTS.md §4.1 — the parameter does not exist in the code; `**kwargs` silently swallows it.
- Drop the unused `pyrr` dev dependency (referenced nowhere in code or docs).
- Update AGENTS.md (append/revise per §1.0): §2.0 layout (`src/`), §2.1 commands, §6.3 legacy-Poetry section (artifacts removed), testing section (pytest/coverage), §4.1 example fix.

## Capabilities

### New Capabilities

- `theme-application`: the durable contract for applying iTerm2 color themes to ManimCE scenes — palette overrides, scene background, optional mobject default-constructor adjustments — plus theme download/caching behavior and the supported Manim version range. This is the first spec for this behavior; today it is only implied by code and scattered docs.

### Modified Capabilities

(none — the project has no existing specs)

## Impact

- **Code**: `manim_themes/` moves to `src/manim_themes/` (absolute imports survive untouched); one-line `NumberPlane` fix in `manim_theme.py`.
- **Packaging**: `pyproject.toml` rewritten (PEP 621 + build backend + tool config); `poetry.lock`/`poetry.toml` deleted; `uv.lock` added; `requirements.txt` regenerated from the lock (loses per-package hashes; RTD unaffected since it runs `pip install .` + `pip install -r requirements.txt`).
- **Dependencies**: `manim ^0.19.0` → `>=0.22,<0.30`; `requests` becomes an explicit runtime dependency; `pyrr` dropped; dev group gains `ruff`, `pyrefly`, `pytest`, `pytest-cov`; existing docs tools (`sphinx`, `myst-parser`, `furo`, `sphinx-copybutton`, `sphinx-autobuild`) and `twine` retained in the dependency groups.
- **Docs**: README example and AGENTS.md sections listed above; `.readthedocs.yaml` unchanged.
- **Process**: work lands on a feature branch with a PR targeting `main` (AGENTS.md §5.2/§5.2.1).