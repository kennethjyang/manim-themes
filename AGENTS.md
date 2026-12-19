# AGENTS.md

Rules and principles for agents working on **this** project.

---

## 1. Core Rules

### 1.0 Document Conventions

When updating this document, append new information or sections. Do NOT delete or overwrite existing content unless explicitly directed. Always ask before making structural changes. When in doubt, keep it.

### 1.1 Forbidden Patterns

The following are **strictly prohibited**:

- Hardcoded secrets, API keys, or credentials.
- `print()` statements in production code (use `logging` via `manim_themes.logger.log` instead).
- `except Exception:` bare excepts.
- `eval()`, `exec()`, `__import__()` at any level.
- `*` imports (`from x import *`).
- Mutating a list while iterating over it.
- Blocking I/O (`requests`, synchronous HTTP clients) inside async functions.
- Committing generated artifacts that are not part of the package (`docs/build/`, `media/`, `__pycache__/`).

### 1.2 Security Rules

Follow the [OWASP Top 10](https://owasp.org/www-project-top-10/) for every piece of code written:

- Never store plaintext secrets. Use `os.environ` when configuration is needed.
- Validate and sanitize all user input (theme names, file paths) before use. Never interpolate untrusted strings into shell commands or URLs.
- Validate all outbound URLs against an allowlist. The only external host this project talks to is `raw.githubusercontent.com` (iTerm2-Color-Schemes); disallow other schemes (`file://`, `gopher://`, `dict://`, ...).
- When writing theme files, write only inside the configured themes directory; never follow untrusted paths out of it.
- Log at structured level. Strip secrets/PII before logging.

### 1.3 Git Operations

- **Never rebase under any circumstance without explicit agreement from the user.** Never assume your decision is correct.
- **Never amend a commit.** Use additional commits instead.
- Never force push.
- **Skill execution is implied authorization.** When a skill is executing — standalone or as part of a chained workflow — the skill's own directives constitute the user's authorization for the git operations it performs (staging, committing, pushing, and opening a PR on the branch it created). Do not halt to request explicit agreement for these. The prohibitions above (rebase, amend, force-push) still apply and are never implied by skill execution.

### 1.4 Core Principles

- **DRY**: Extract repeated logic into functions, classes, or utilities. No copy-paste code blocks greater than three lines.
- **KISS**: Prefer simple, readable code over clever solutions. If a solution requires more than three levels of indentation or a helper function with more than 10 lines, reconsider it.
- **YAGNI**: Do NOT build features, abstractions, or configurations not required by the current spec. No generic "future-proof" wrappers. Ad-hoc solutions are acceptable as long as they serve a present requirement.
- **No Unneeded Refactoring**: Do not refactor working code for style, naming, or structure unless it directly addresses a bug, improves performance, or is required by the current spec. Refactoring without a clear purpose wastes time and introduces risk.
- **Single Responsibility**: Each module, class, and function must have one reason to change.
- **Open/Closed**: Extend via composition — not by modifying existing logic.
- **Dependency Inversion**: Depend on abstractions for external services (e.g. theme downloading). Inject implementations so tests can substitute them.

### 1.5 Binary and System Package Installation

- **Never install binaries or system packages permanently.** Do not download executables into `~/bin`, `/usr/local/bin`, user TeX trees, or similar locations, and do not run `dnf`/`apt`/`snap` installs without explicit user consent. (Project-local virtualenv dependencies via `uv` are governed by §3.1 and are unaffected.)
- When a task requires a missing binary or system dependency (`ffmpeg`, LaTeX, `dvisvgm`, `gh`, ...), **notify the user** with the exact package/command needed so they can install it properly themselves, and wait for their confirmation before relying on it for verification.
- Temporary, self-contained workarounds (e.g. extracting a file into a `/tmp` scratch dir for a single check) are acceptable only if disclosed to the user in the same report.

---

## 2. Project Context

`manim-themes` is a Python package that themes [Manim](https://www.manim.community) scenes with [iTerm2 color themes](https://iterm2colorschemes.com). It downloads `.itermcolors` files from the iTerm2-Color-Schemes GitHub repo, parses them, and overrides the default Manim configuration with colors derived from the selected theme. Documentation is built with Sphinx (MyST markdown) and served on Read the Docs.

### 2.0 Expected Project Layout

```
manim-themes/
├── src/manim_themes/          # The package (src layout)
│   ├── docbuild/              # Custom Sphinx directives (manta_directive)
│   ├── __init__.py            # Re-exports the public API (apply_theme, download/load)
│   ├── logger.py              # Shared logger setup
│   ├── manim_theme.py         # apply_theme, theme download/load (core API)
│   └── theme_preview.py       # Theme preview helpers
├── tests/                     # pytest suite (no network calls, no Manim renders)
├── examples/                  # Runnable Manim examples & theme previews
│   ├── config_example/
│   ├── manim_examples/
│   └── theme/
├── docs/                      # Sphinx documentation
│   ├── source/                # MyST markdown sources, conf.py
│   └── Makefile / make.bat
├── openspec/                  # Spec-driven change workflow (OpenSpec)
├── resources/                 # README assets (gifs, screenshots)
├── pyproject.toml             # PEP 621 metadata, dependencies & tool config
├── uv.lock                    # Locked dependency set (uv)
├── requirements.txt           # `uv export` output consumed by Read the Docs
├── .readthedocs.yaml          # RTD build configuration
└── README.md
```

Misc details:

- The `tests/` suite lives at the repo root and runs against the editable install created by `uv sync` (src layout — imports resolve via `site-packages`, never the working tree). See §3.5 for conventions.
- `poetry.lock`, `poetry.toml`, and the former `[tool.poetry]` sections were removed in the uv migration (§6.3). `requirements.txt` is derived from `uv.lock` via `uv export --no-emit-project --no-hashes` — it intentionally carries no sha256 hashes (RTD does not require them). Regenerate it whenever dependencies change so Read the Docs keeps building.
- Theme files downloaded at runtime are cached in `./media/themes` (gitignored); never commit them.

### 2.1 Quick Commands

| Command | Purpose |
|------------|---------|
| `uv sync` | Create/update the virtualenv from `pyproject.toml` |
| `uv run pytest` | Run the test suite (coverage via `--cov=manim_themes`, wired in `[tool.pytest.ini_options]`) |
| `uv run ruff check .` | Lint |
| `uv run ruff format .` | Format |
| `uv run pyrefly check` | Type-check |
| `uv build` | Build the distributable package |
| `uv export --no-emit-project --no-hashes -o requirements.txt` | Regenerate the RTD requirements file from `uv.lock` |
| `sphinx-autobuild ./docs/source/ ./docs/build/html/` | Live-reload docs while editing |
| `manim examples/manim_examples/theme_example.py <Scene> -pqm` | Render an example scene |

---

## 3. Python Conventions

### 3.1 Language & Tooling

- **Python**: 3.13+ by default (`from __future__ import annotations`). Versions may vary per environment — keep code compatible with the range declared in `pyproject.toml` (`requires-python`).
- **Package manager**: `uv` — the **only** supported package manager for local development. Never use `pip` or `poetry` directly.
- **Type checking**: `pyrefly`
- **Linting & formatting**: `ruff` (line-length 88; replaces flake8/black/isort)
- **Testing**: `pytest`

### 3.2 Style

- Use 4 spaces for indentation. No tabs. Maximum line length: 88 characters (matches `ruff format`).
- Follow [PEP 8](https://peps.python.org/pep-0008/) and [PEP 484](https://peps.python.org/pep-0484/).
- All public functions and classes MUST have type hints and a docstring (Google or Sphinx style — this repo currently uses Sphinx-style `:param:`/`:return:`; new code may use either, but stay consistent within a file).
- Private functions prefixed with `_`.
- Functions: `snake_case`. Constants: `UPPER_SNAKE_CASE`.

### 3.3 Error Handling

- Raise typed exceptions. Define domain-specific exceptions in `manim_themes/` (e.g. raise `FileNotFoundError` for missing themes, as `manim_theme.py` does today).
- Catch at the boundary (the public API functions), not inside logic.
- Never swallow exceptions silently.

### 3.4 Async

- This project is synchronous. Do not introduce `async`/`await` unless a concrete requirement demands it, and never mix blocking I/O (`requests`) into async contexts.

### 3.5 Testing

- Each public function or class must have at least one test.
- Tests live flat in `tests/` at the repo root (no `tests/unit/` or `tests/integration/` split today).
- Coverage is wired through pytest: `[tool.pytest.ini_options] addopts = "--cov=manim_themes --cov-report=term-missing"` — plain `uv run pytest` already reports it against the `src/` layout.
- Mock external services — **no real network calls in tests**. `download_iterm2_theme` hits GitHub; mock `requests` (or the download function itself) in every test that would otherwise reach the network.
- Do not invoke full `manim` renders in tests; rendering requires system dependencies (ffmpeg, LaTeX) and is slow. Importing `manim` (needed by the `apply_theme` tests, which use a stub scene) is fine — see §6.5 for the system libraries it needs.
- `apply_theme` mutates `manim` module-level attributes and class `__init__` defaults process-wide. Every test that calls it MUST use the save/restore pattern (`restore_manim_state` in `tests/test_manim_theme.py`), or state leaks into other tests and modules.
- Test filenames inherit the parent directory structure with `_` as delimiters to avoid filename collisions.
  - `src/manim_themes/manim_theme.py` → `tests/test_manim_theme.py`
  - `src/manim_themes/docbuild/manta_directive.py` → `tests/test_docbuild_manta_directive.py`

---

## 4. Framework Conventions

### 4.1 Manim Integration

- Theming is applied inside a `Scene.setup()` via `apply_theme(manim_scene=self, theme_name=..., themes_dir=...)` from `manim_themes.manim_theme` (the public API is re-exported from the `manim_themes` package root). Keep this entry point as the single public API for applying themes. There is no `light_theme` parameter — it never existed in the code and is silently swallowed by `**kwargs`; do not document or use it.
- Themes are derived from iTerm2 `.itermcolors` files; color derivation logic must stay pure (dict in → colors out) so it can be tested without Manim.
- Examples in `examples/` are runnable scripts (`if __name__ == '__main__'` invokes the `manim` CLI). Keep them consistent with the README's minimal example when the API changes.

### 4.2 Theme Downloading & Caching

- Themes are downloaded from `https://raw.githubusercontent.com/mbadolato/iTerm2-Color-Schemes/...` and cached under `./media/themes/<ThemeName>.itermcolors`.
- Download logic must be idempotent: skip the network when the cached file exists (as `load_iterm2_theme` does today).
- Any new external source of themes must go through the same allowlisted download path (§1.2).

### 4.3 Documentation (Sphinx)

- Docs sources are MyST markdown in `docs/source/` (`.md`, not `.rst`); `conf.py` wires the extensions.
- Custom Sphinx directives live in `manim_themes/docbuild/` — they ship with the package, so they must stay importable and typed.
- Read the Docs builds from `.readthedocs.yaml` + `requirements.txt`; keep `requirements.txt` in sync when dev/docs dependencies change.
- After doc-visible changes, build docs locally (`sphinx-autobuild`, §2.1) before declaring done.

---

## 5. Git Conventions

### 5.1 Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add catppuccin theme preview example
fix: correct light-theme background color derivation
docs: update AGENTS.md with new config variables
test: add unit tests for theme loading
chore: migrate dependency management to uv
```

### 5.2 Branching

- Main branch is `main`.
- Feature branches: `feat/<short-desc>` or `fix/<short-desc>`.
- Never commit directly to `main`. Always create a feature branch first, then open a PR targeting `main`.

### 5.2.1 Agent Workflow

When auditing or modifying AGENTS.md (or any file):
1. Create a feature branch: `git checkout -b docs/<short-desc>` (or `feat/`, `fix/`).
2. Make changes and commit on the feature branch.
3. Push the feature branch and open a PR with `gh pr create --base main`.
4. Never commit or push directly to `main` or `master`.

### 5.3 Code Review

- All changes require at least one other reviewer (automated checks are mandatory but not sufficient).
- No merging without passing CI (lint → type-check → test).

### 5.4 Pull Request Templates

If a `.github/PULL_REQUEST_TEMPLATE.md` file exists, it MUST be used when creating PRs. Fill out every section — do not leave any section blank. If a section does not apply, write `N/A` rather than skipping it.

---

## 6. Operational Rules

Session learnings — critical gotchas that affect how code must be written and tested.

### 6.1 Network Dependency at Runtime

`load_iterm2_theme` downloads themes on first use. Code paths under test must never depend on live GitHub availability: mock the download, or pre-place a fixture `.itermcolors` file in the themes dir.

### 6.2 Manim Rendering Is Not a Test Surface

Example scenes require `manim`, ffmpeg, and (for `m.Text`) LaTeX. Verifying an example means checking it parses/imports and the theme applies — not rendering video in CI or in agent sessions unless explicitly asked.

### 6.3 Legacy Poetry Artifacts (Removed)

`poetry.lock`, `poetry.toml`, and the `[tool.poetry]` sections of `pyproject.toml` were removed in the move to uv. Do not run `poetry` commands. Dependencies now live only in `pyproject.toml` (`[project]` dependencies + `[dependency-groups] dev`); `uv.lock` is the lock file, and `requirements.txt` is regenerated from it with `uv export --no-emit-project --no-hashes` (§2.0).

### 6.4 Unreachable Code

Code that can never execute is a smell. Remove dead code to avoid coverage gaps and confusion.

### 6.5 System Dependencies for Tests and sdist Builds

`import manim` loads `manimpango`, which needs the system Pango/Cairo runtime libraries. On Linux, `manimpango` and `pycairo` publish no wheels — `uv sync` builds them from sdists, so the build also needs Pango/Cairo/GLib development headers plus their pkg-config chain (freetype, libpng, libxml2, X11, ...) and the Python development headers (`Python.h`). Read the Docs installs `libpango1.0-dev` via `.readthedocs.yaml`. On a fresh Linux machine, install the distro equivalents before `uv sync` (e.g. Fedora/Nobara: `sudo dnf install pango-devel cairo-devel glib2-devel python3-devel`).

---

## 7. Session Learnings

Discovery notes about the codebase.

### 7.1 README is the source of truth for project layout

The `README.md` may show a more up-to-date project structure. When in doubt, use it to verify the layout in section 2.0.

### 7.2 OpenSpec governs planned changes

`openspec/` holds the spec-driven change workflow. For non-trivial feature work, follow the OpenSpec process rather than editing code directly.

---

## 8. Checklist Before Marking a TODO Complete

- [ ] All type annotations present (no `Any` unless justified and documented).
- [ ] Docstrings on all public APIs.
- [ ] Unit tests written and passing (`uv run pytest`).
- [ ] No real network calls or full Manim renders in tests.
- [ ] `ruff check` and `ruff format --check` pass.
- [ ] `pyrefly check` reports zero errors on changed files.
- [ ] No hardcoded secrets or credentials introduced.
- [ ] Outbound URLs still within the allowlist (§1.2).
- [ ] `requirements.txt` regenerated if dependencies changed.
- [ ] Docs build cleanly if user-facing behavior changed.