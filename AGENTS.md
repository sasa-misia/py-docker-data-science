# AGENTS.md

Instructions for AI assistants, and people, who change this repository. The only source: other files point here.

A Python data science environment in Docker (kernel for Spyder and Jupyter, JupyterLab, VS Code), for Windows, macOS and Linux.

Read first: [README.md](README.md), then [How it works](docs/how-it-works.md), which says what each file is for.

## Commands

```bash
docker compose run --build --rm python bash docker/check.sh   # before a commit, see below
docker compose up -d                                        # start
docker compose exec python zsh                                # enter
```

## Rules

- Check what the change can break, no more. Only manuals (`*.md`, `LICENSE`): no check. Anything else: the check above,
  once, before the commit. While working, or when it grows slow: only the part that you touch.
- Never invent: say what you assumed or did not check. Errors are never hidden.
- Reuse before writing; remove what a change leaves unused. The simplest thing that works.
- Files with `eol=lf` (scripts, Dockerfile) must stay so, or they break in the container.
- Names (`python-ds`, service `python`) are used in the manuals and by the users: change them everywhere or not at all.
- `scripts/`, `notebooks/`, `data/` and `kernel/` hold the personal work of the user: git ignores them, never touch or read them unasked.
- Libraries only in `pyproject.toml`, with `uv.lock` updated in the same commit. Criteria: [Libraries](docs/libraries.md#why-these).
- Every library must work on both amd64 and arm64, without a graphics card.
- The kernel ports stay on `127.0.0.1`: whoever reaches a kernel can run code.
- Behaviour, manual and `CHANGELOG.md` change together. English everywhere.
- No secrets in files or images. The container of the user may be running: do not stop it without asking.

## How work flows

Branch, check, Conventional Commit, pull request against `main`. The maintainer merges; never push to `main`.

| I want to… | Read |
| --- | --- |
| Know what users read | [User guide](docs/user-guide.md) |
| Change the project | [CONTRIBUTING.md](CONTRIBUTING.md) |
