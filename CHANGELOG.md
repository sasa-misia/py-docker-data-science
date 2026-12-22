# Changelog

What users notice, newest first.

## [Unreleased]

### Added

- MIT licence.
- VS Code environment with debugger, variable viewer, tables, CSV, Office, PDF and picture previews.
- zsh with Oh My Zsh, suggestions and colours.
- JupyterLab on request.
- Locked versions of every library, and a check on Intel/AMD and ARM.
- Manuals in `docs/`.

### Changed

- **Containers, services and images have new names** (`python-ds…`): remove the old ones, then build again.
- Python 3.13 instead of 3.12.
- The libraries are in `pyproject.toml` instead of `requirements/`. The list was reviewed: see
  [Libraries](docs/libraries.md#why-these).
- The files of the image are in `docker/`; `build-images` became `docker buildx bake`.
- Kernel and JupyterLab can be reached only from your computer.

### Removed

- The optional requirements (llama-cpp-python, autoawq, txtai).
