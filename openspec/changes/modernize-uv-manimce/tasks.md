# Tasks

## 1. Branch and packaging foundation

- [x] 1.1 Create feature branch `feat/modernize-uv-manimce` off `main` (AGENTS §5.2.1). Verify: `git branch --show-current` reports the branch.
- [x] 1.2 Rewrite `pyproject.toml` as PEP 621: `[project]` (name `manim-themes`, version `0.2.0`, `requires-python = ">=3.11"`, dependencies `manim>=0.22,<0.30` + `requests`), `[dependency-groups] dev` (ruff, pyrefly, pytest, pytest-cov, sphinx, sphinx-autobuild, sphinx-copybutton, myst-parser, furo, twine — no `pyrr`), `[build-system]` with the `uv_build` backend (design D1; hatchling is the designated fallback), plus `[tool.ruff]` (line-length 88), `[tool.pytest.ini_options]` (`addopts = "--cov=manim_themes --cov-report=term-missing"`), and `[tool.coverage.*]` sections; delete all `[tool.poetry]` sections. Verify: `uv lock` resolves and `uv sync` succeeds.
- [x] 1.3 Move the package: `git mv manim_themes src/manim_themes`, then add `src/manim_themes/__init__.py` (the package is currently a PEP 420 namespace package with no `__init__.py`; uv_build requires one) re-exporting the public API (`apply_theme`, `download_iterm2_theme`, `load_iterm2_theme`). Verify: `uv sync` resolves the editable install and `uv run python -c "import manim_themes; print(manim_themes.__file__)"` points inside `src/`; `from manim_themes import apply_theme` works.
- [x] 1.4 Delete `poetry.lock` and `poetry.toml`. Verify: files gone; `uv lock` still resolves cleanly.

## 2. Code changes (manim 0.22 compatibility + validation)

- [x] 2.1 Add theme-name validation to the download path (design D7): strict allowlist regex (letters, digits, space, `.`, `_`, `-`), `ValueError` naming the offending input before any URL construction, percent-encoded path segment. Both `download_iterm2_theme` and `load_iterm2_theme` covered. Verify: unit tests in `tests/test_manim_theme.py` — a name with `/`, `..`, or URL control characters raises `ValueError` with mocked `requests.get` asserting zero calls; a valid name with spaces passes and produces an encoded URL.
- [x] 2.2 Fix `m.NumberPlane().set_default(...)` → class-level `m.NumberPlane.set_default(...)` in `manim_theme.py` (drop the throwaway instance). Verify: test asserting the `NumberPlane` class defaults carry `background_line_style`/axis configs after `apply_theme`, with `NumberPlane.__init__` monkeypatched to fail if instantiated during `apply_theme`.
- [x] 2.3 Compatibility pass against installed manim 0.22.x: run the full `apply_theme` flow (stub scene + fixture theme file) and fix anything the API surfaces (e.g. `set_default` semantics drift, renamed constants). Verify: `uv run python -c "import manim; print(manim.__version__)"` reports 0.22.x; every `apply_theme` test green; example scripts still import (`uv run python -c "import examples.manim_examples.theme_example"` or equivalent import smoke).

## 3. Test suite

- [x] 3.1 Complete `tests/test_manim_theme.py`: pure derivation tests (`rgb_dict_to_hex`, palette mapping), download/cache tests (mocked `requests.get`; cache-hit with a fixture `.itermcolors`; `FileNotFoundError` for an unknown theme), validation cases from 2.1, and `apply_theme` tests using a stub scene (`.camera` accepting `background_color`) with a save/restore fixture for the mutated `manim` module attributes (design D5 — pollution guard), asserting background, palette overrides, and default-constructor adjustments land, including the `skip_default_constructor_adjustment=True` path. Verify: `uv run pytest tests/test_manim_theme.py` green; no network access observed.
- [x] 3.2 Add remaining AGENTS §3.5 test files: `tests/test_logger.py`, `tests/test_theme_preview.py`, `tests/test_docbuild_manta_directive.py` — at least one test per public symbol that can be exercised without rendering or network (directive: import + setup basic behavior; theme_preview: importable public helpers). Document in the task log any public symbol deliberately left untested and why. Verify: `uv run pytest` collects and passes all four test files.
- [x] 3.3 Coverage wiring check: `uv run pytest` reports `--cov=manim_themes` term-missing output resolving to `src/manim_themes/` files (editable src layout). Verify: coverage table lists `src/manim_themes/manim_theme.py` etc., not empty.

## 4. Dependency export and documentation

- [x] 4.1 Regenerate `requirements.txt` via `uv export` from the new lock, excluding the project itself (RTD runs `pip install .` separately) and including the dev/docs tools RTD needs. Verify exact flags against `uv export --help` (design D4: `--no-emit-project`; hashes intentionally absent). Verify: output contains `manim` and the sphinx stack, does not contain the `manim-themes` project entry, and `pip install -r requirements.txt --dry-run` parses.
- [x] 4.2 Fix the README drift (user decision (a)): remove `light_theme=True` from the minimal example and align it with the real `apply_theme` signature. Verify: the README example matches the signature in `src/manim_themes/manim_theme.py` (manual diff; `grep -n light_theme README.md` returns nothing).
- [x] 4.3 Update `AGENTS.md` per §1.0 (append/revise, preserve existing content): §2.0 layout (`src/` package, `uv.lock`, `tests/`), §2.1 commands (add coverage/pytest notes), §3.5 (suite now exists; pytest-cov), §4.1 (remove `light_theme` from the example), §6.3 (Poetry artifacts removed — revise the legacy-artifacts section), and document system deps needed to run tests (`import manim` requires libpango/cairo; RTD already installs them). Verify: `git diff AGENTS.md` shows only sanctioned revisions; no unrelated content deleted.

## 5. Integration verification and PR

- [x] 5.1 Full quality gate on the changed tree: `uv sync` → `uv run ruff check .` → `uv run ruff format --check .` → `uv run pyrefly check` (zero errors on changed files, AGENTS §8) → `uv run pytest` (green with coverage). Verify: all commands exit 0.
- [x] 5.2 Build and install smoke: `uv build`; in a fresh throwaway venv `pip install dist/*.whl manim` and `python -c "import manim_themes; from manim_themes import apply_theme"`. Verify: wheel installs and imports (design D1 risk check for the uv_build backend).
- [x] 5.3 Local docs build: `sphinx-build docs/source /tmp/docs-build` (or sphinx-autobuild smoke) confirming the `docbuild` directive and MyST sources build under the new structure. Verify: build exits 0.
- [x] 5.4 Commit with Conventional Commits, push `feat/modernize-uv-manimce`, open PR with `gh pr create --base main` (no PR template exists — none to fill). Verify: PR URL returned; PR body summarizes the change and the requirements.txt hash-loss diff.

## Workflow follow-up

- User republishes to PyPI after the PR merges (out of scope for implementation).
- Watch the Read the Docs build after merge; if the `uv_build` backend misbehaves there, apply the designated hatchling fallback (design D1) in a follow-up commit.
- Archive the change via the openspec archive workflow after review requirements are satisfied (AGENTS §5.3: at least one other reviewer, CI-equivalent checks green).