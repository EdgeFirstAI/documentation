# Copilot Instructions

This file provides guidance to GitHub Copilot and Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is the **official unified documentation** for the EdgeFirst suite, published as an MkDocs Material site at https://doc.edgefirst.ai. It is maintained by Au-Zone Technologies (https://www.edgefirst.ai, also https://www.au-zone.com).

The EdgeFirst suite consists of two major products:

- **EdgeFirst Studio** — A cloud SaaS platform for the complete ML lifecycle: dataset management, annotations, model training, validation, and deployment. It is the central hub of the EdgeFirst ecosystem.
- **EdgeFirst Perception** — An Apache 2.0 open-source suite of software components for embedded edge deployments, hosted at https://github.com/EdgeFirstAI. It implements the optimized runtime for EdgeFirst, with a special focus on EdgeFirst Studio integrations for dataset capture and model deployment.

### Supported Platforms

EdgeFirst Studio and Perception are optimized for edge devices:

- **NXP i.MX 8M Plus** and **NXP i.MX 95** (primary targets)
- **Kinara Ara-2** (now NXP Ara240)
- **NVIDIA Jetson**
- **Raspberry Pi with Hailo-8/8L** accelerators (support in progress)
- Additional platforms are continuously being added

Hardware modules are available at https://www.au-zone.com/edgefirstmodules.

## Common Commands

```bash
# Setup: uv creates .venv from uv.lock (Python version from .python-version)
uv sync

# Local development server
uv run properdocs serve       # http://localhost:8000/

# Strict build with spell check (runs on every pull request in the build workflow)
uv run properdocs build -s

# Build for a specific Studio instance (test, stage or saas; default test)
STUDIO_INSTANCE=saas uv run properdocs serve

# Versioned deploy with mike (used in CI and for local verification)
uv run mike deploy -r <branch> <version> <alias>
uv run mike serve

# Markdown linting (used in CI)
npx markdownlint-cli2 "docs/**/*.md"
```

## Architecture

### Site Structure

- `mkdocs.yml` — Central configuration: nav structure, plugins, hooks, theme, markdown extensions
- `hooks/studio_instance.py` — Build hook pointing `instance.edgefirst.studio` at the instance being built
- `macros.py` — Jinja macros (`figure`, `img`, `video`, `studio_url`, `studio_link`)
- `pyproject.toml` / `uv.lock` — Build dependencies; Dependabot updates the lock file and GitHub Actions in one weekly pull request
- `docs/` — All documentation content organized by product area
- `docs/.nav.yml` — Top-level navigation structure (used by `awesome-nav` plugin)
- `docs/discrete/` — Reusable doc fragments included across multiple pages (excluded from direct nav)
- `docs/includes/abbreviations.md` — Global abbreviation definitions (auto-appended to every page)
- `docs/assets/known_words.txt` — Custom dictionary for the spellcheck plugin
- `overrides/main.html` — Jinja2 template override (announcement banner linking back to Studio)
- `docs/stylesheets/extra.css` — EdgeFirst brand colors and theme customizations
- `images_with_layers.pptx` — Source PowerPoint for documentation images with editable layers

### Discrete Documentation Pattern

This is the most important architectural pattern. Reusable content lives in `docs/discrete/` and is included via:

```markdown
{% include-markdown "discrete/models/train_vision.md" heading-offset=0 %}
```

This allows a single source of truth for content that appears in multiple pages. The `include-markdown` plugin handles relative URL rewriting. The `docs/discrete/` directory is excluded from direct site output via `exclude_docs: /discrete` in `mkdocs.yml`.

### Branches and Publishing

The site uses `mike` for version management. Pull requests target `test`; content is then promoted `test` → `stage` → `saas` → `main`. See [CONTRIBUTING.md](../CONTRIBUTING.md) for the full workflow.

| Branch | Purpose | Studio host |
|--------|---------|-------------|
| `test` | Testing/preview; target of every pull request | `test.edgefirst.studio` |
| `stage` | Staging | `stage.edgefirst.studio` |
| `saas` | Production (set as `latest` default) | `edgefirst.studio` |
| `main` | Mirror of `saas`; not published | — |

- CI publishes on push to `test`, `stage` and `saas` (`.github/workflows/publish.yml`) to GitHub Pages via the `gh-pages` branch.
- Pull requests run a strict build and a branch guard (`.github/workflows/build.yml`, `.github/scripts/branch-guard.sh`).
- `.github/workflows/promote.yml` opens promotion pull requests that make the target branch identical to the source, and rebuilds an open one when its target changes.
- Never merge `main`, `saas` or `stage` into `test`, and never branch from them.

### EdgeFirst Studio Links

All branches hold identical content. Write `instance.edgefirst.studio` for links to the Studio instance matching the docs version; `hooks/studio_instance.py` replaces it at build time from the `STUDIO_INSTANCE` environment variable (`test`, `stage` or `saas`; default `test`). Write a literal host only when the text is about one specific instance: pages describing the instances or how to connect to each one, and content that only exists in production, such as public datasets, which link to `https://edgefirst.studio`. A hyperlink to `test.edgefirst.studio` or `stage.edgefirst.studio` fails the strict build unless the page sets `studio_literal_links: true` in its front matter.

### Key Plugins

- **awesome-nav**: Navigation from `.nav.yml` files
- **include-markdown**: Discrete doc inclusion with `rewrite_relative_urls: true` and `heading_offset: 1`
- **mkdocstrings**: Python API reference generation (used for Perception API docs)
- **spellcheck**: symspellpy + codespell backends with `known_words.txt` dictionary; strict mode only
- **social**: Auto-generates social cards with navy (#3E3371) background

## Conventions

- Filenames must be **lowercase** (no "Projects", use "projects")
- Images go in a local `assets/` subfolder alongside the doc that uses them
- Use descriptive image names (never "image-1")
- No screenshots from private customer data — use Au-Zone/EdgeFirst datasets only
- Use `images_with_layers.pptx` for images that need annotations/drawings (1005x660 for Studio home screenshots)
- Remove unused images from assets folders
- Add new technical terms to `docs/assets/known_words.txt` to pass spellcheck
- New abbreviations should be added to `docs/includes/abbreviations.md`
- Navigation pages use `{% include-markdown %}` for wizard-style flows with prev/next buttons at the bottom
