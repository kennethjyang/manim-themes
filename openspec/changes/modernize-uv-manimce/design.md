# Design

## Context

See proposal.md — Why. Current state that shapes the approach:

- Legacy `[tool.poetry]` `pyproject.toml` with a flat `manim_themes/` package; `poetry.lock`/`poetry.toml` present; `requirements.txt` is a 1381-line Poetry export with sha256 hashes, consumed by Read the Docs (`.readthedocs.yaml`: `pip install .` + `pip install -r requirements.txt`, python 3.11, apt `libpango1.0-dev`).
- `manim_theme.py` imports `requests` (undeclared) and mutates module-level attributes of the `manim` package (`m.WHITE = ...`) plus class-level `set_default` calls; `apply_theme` takes a scene object and assigns `scene.camera.background_color`.
- Verified against the manim 0.22.1 wheel: every symbol used survives (`set_default` at `mobject/mobject.py:262`, `camera.background_color`, all mobject classes, `QUALITIES`, `ManimColor.lighter/darker`). manim 0.30.0a1 is an alpha (still Cairo-based) — excluded from the range.
- No `tests/` directory; AGENTS.md §3.5 fixes test naming (`tests/test_manim_theme.py` style) and forbids network/rendering in tests.

## Goals / Non-Goals

**Goals:**

- pyproject.toml as the single source of truth for every first-party dependency; `uv.lock` + regenerated `requirements.txt` derived from it.
- A package that installs, imports, type-checks, lints, and tests cleanly under uv on the declared Python range, and builds a wheel publishable to PyPI as-is.
- Tests that exercise the real `manim` 0.22.x API surface without rendering and without network.

**Non-Goals:**

- ManimGL (`manimgl`) support — explicitly dropped by user decision.
- Implementing `light_theme` (docs are corrected to match the code instead; a real feature needs its own change).
- CI workflows (none exist today; adding them is a separate concern).
- Refactoring `apply_theme` beyond the `NumberPlane` instance fix — the module-attribute mutation pattern stays (it is the established theming mechanism; changing it is a redesign, not a modernization).
- Publishing to PyPI — the user does that after the PR.

## Decisions

### D1: Build backend — `uv_build` (uv init --lib default), hatchling as fallback

uv 0.14's `uv init --lib` scaffolds the `uv_build` backend with a `src/` layout. It is PEP 517-conformant, so `uv build`, `twine`, and pip/RTD build isolation all work. Alternative: `hatchling` — more battle-tested in RTD-style pipelines, but not the "modern uv" default the user asked for. If the RTD build (or `pip install dist/*.whl` locally) shows any friction, switching to hatchling is a two-line pyproject change; this is the designated fallback, not a reason to pre-emptively pick it.

### D2: `src/manim_themes/` layout

uv init library standard; prevents accidentally importing the package from the repo root during tests (a classic source of "works locally, broken on PyPI"). All imports in the codebase are absolute (`from manim_themes.logger import log`), so no import rewrites are needed; the editable install created by `uv sync` resolves them.

### D3: One `dev` dependency group

All tooling (ruff, pyrefly, pytest, pytest-cov, sphinx stack, twine) in a single `dev` group instead of split `dev`/`docs`/`publish` groups. `uv sync` installs `dev` by default; RTD consumes `requirements.txt`, not groups; splitting buys nothing today (YAGNI). `pyrr` is dropped — referenced nowhere in code or docs.

### D4: requirements.txt regeneration

`uv export` from the new lock, excluding the project itself (RTD installs it separately via `pip install .` — emit it and pip would try to reinstall the package from the export). Verify exact flags during implementation (`--no-emit-project`; dev group inclusion). Accepted diff: uv export emits no sha256 hashes (Poetry did). RTD does not require hashes; this is recorded here so the diff in review is not a surprise.

### D5: Test strategy — real manim, stub scene, mocked network

- **Pure derivation** (`rgb_dict_to_hex`, palette mapping): direct unit tests, no manim needed.
- **`apply_theme`**: import real `manim` (imports fine without ffmpeg/LaTeX/rendering — AGENTS §6.2), pass a minimal stub scene whose `.camera` accepts `background_color` assignment. This exercises the actual 0.22.x API surface (set_default calls, ManimColor arithmetic) rather than mocking it away.
- **Download/cache**: mock `requests.get` (AGENTS §3.5/§6.1); place a fixture `.itermcolors` file for cache-hit tests.
- **State pollution guard**: `apply_theme` mutates `manim` module attributes (`m.WHITE` etc.). Every test that calls it MUST restore the originals via a save/restore fixture, or tests leak state into each other and into subsequent modules.
- Coverage wired through pytest: `--cov=manim_themes --cov-report=term-missing` in `[tool.pytest.ini_options] addopts` (import-name based, works with the src layout).

### D6: pyrefly configuration for src layout

Add `pyrefly` to the dev group and a `[tool.pyrefly]` section. The exact key for pointing pyrefly at `src/` (search path vs project includes) is verified against pyrefly 1.5.3's shipped config schema at implementation time (`pyrefly --help` / docs), not guessed; `uv run pyrefly check` must report zero errors on the package.

### D7: Theme-name validation (AGENTS §1.2 compliance)

Theme names are currently interpolated raw into the GitHub raw URL. Add a strict allowlist regex (letters, digits, space, `.`, `_`, `-` — sufficient for all upstream scheme names, which contain spaces) checked before any URL construction; reject with `ValueError` (typed domain error per AGENTS §3.3) naming the offending input; percent-encode the path segment when building the URL. Validation lives in the download path so both `download_iterm2_theme` and `load_iterm2_theme` are covered. The spec (`theme-application`) states the behavior; this is the mechanism.

Update (2026-12-19, discovered during task 5.3 docs-build verification): upstream iTerm2-Color-Schemes renamed many schemes to human-readable names and some names contain `+` (`Dracula+`, `Dark+`). The allowlist now also permits `+` (safe in URL path segments and filenames), and the docs/example theme lists were updated to current upstream names so the rendered theme carousels resolve.

### D8: Version and process

0.1.3 → 0.2.0 (dependency floor + packaging restructure + validation error path = minor bump under semver for a 0.x package). Work lands on `feat/modernize-uv-manimce`, conventional commits, PR targeting `main` (AGENTS §5.2/§5.2.1). No `.github/PULL_REQUEST_TEMPLATE.md` exists, so no template obligations.

## Risks / Trade-offs

- **[manim 0.19 → 0.22 semantic drift in `set_default`/defaults]** — symbols verified present, but defaults *semantics* could have shifted. → Mitigation: tests assert each default-constructor adjustment actually lands on the class defaults; if a class moved, the test names it and the fix is local to `apply_theme`.
- **[uv_build backend unproven in this project's RTD pipeline]** — new backend, RTD builds with plain pip on ubuntu-22.04. → Mitigation: `uv build` + `pip install dist/*.whl` + import smoke test locally before the PR; hatchling fallback (D1) if RTD breaks.
- **[Tests importing manim need system pango/cairo]** — `import manim` loads manimpango, which needs libpango at the system level. → RTD already installs `libpango1.0-dev`; document the system deps in AGENTS.md so test setup on a fresh machine is explicit. Not a CI concern today (no CI exists).
- **[Module-attribute mutation leaks across tests]** — `m.WHITE = ...` persists process-wide. → Mitigation: mandatory save/restore fixture (D5); review checklist item.
- **[requirements.txt hash loss]** — RTD installs unpinned-by-hash; supply-chain surface slightly wider than before. → Accepted: RTD's own config never required hashes; uv lock remains the reproducible artifact for development.

## Migration Plan

1. Feature branch; rewrite pyproject; move package to `src/`; fix code; add tests/config; regenerate lock + requirements.txt; delete poetry files; update README/AGENTS.md.
2. Verify: `uv sync` → `ruff check` + `ruff format --check` → `pyrefly check` → `pytest --cov` → `uv build` → `pip install` wheel + import smoke → local Sphinx build.
3. Push, open PR. User republishes to PyPI after merge.
4. Rollback: the branch is self-contained; `main` is untouched until merge. If RTD fails post-merge, flip the backend to hatchling (D1) in a follow-up commit — no lockfile surgery needed beyond `uv lock`.