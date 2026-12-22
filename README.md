# py-docker-data-science

A complete Python data science environment in Docker: the libraries, a kernel for Spyder and Jupyter,
JupyterLab and VS Code ready to debug. The only thing to install on your computer is Docker.

- **Works everywhere**: Windows, macOS (Intel and Apple Silicon) and Linux.
- **Same versions for everyone**: every library is locked in [uv.lock](uv.lock).
- **Three sizes**: `small`, `normal` and `large`, from tables and charts to deep learning.
- **Comfortable terminal**: zsh with Oh My Zsh, suggestions and colours.

## Start

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and open it.
2. Then choose how you like to work:

| I use | Do this |
| --- | --- |
| **VS Code** | Install the *Dev Containers* extension, open this folder, choose **Reopen in Container** |
| **JupyterLab** | `docker compose --profile lab up`, then open the address shown |
| **Spyder**, or a terminal | `docker compose up -d` |

The first time it downloads and builds the image, which takes some minutes.

## Learn more

| I want to… | Read |
| --- | --- |
| Use Spyder, notebooks, the debugger; change size | [User guide](docs/user-guide.md) |
| See the libraries, add or remove one | [Libraries](docs/libraries.md) |
| Know how the project is made | [How it works](docs/how-it-works.md) |
| Change the project | [Contributing](CONTRIBUTING.md) |
| See what changed | [Changelog](CHANGELOG.md) |

Free to use, change and share: [MIT licence](LICENSE).
