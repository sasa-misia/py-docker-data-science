# How it works

```mermaid
flowchart LR
    P[pyproject.toml<br/>uv.lock] --> D[docker/Dockerfile] -->|VARIANT| I[python-ds:normal]
    I --> K[container python-ds<br/>kernel] & L[container python-ds-lab<br/>JupyterLab]
    V[VS Code] --> K
    S[Spyder] -->|ports 8888-8892| K
    B[Browser] -->|port 8900| L
    F[this folder] <-->|/workspace| K & L
```

| File | Job |
| --- | --- |
| `pyproject.toml`, `uv.lock` | The libraries, and their exact versions |
| `docker/Dockerfile` | The image: system tools, libraries, user, terminal |
| `docker/start-kernel.sh` | Starts the kernel and writes the file to connect with |
| `docker/zshrc` | The terminal |
| `docker/check.sh`, `docker/ask_kernel.py` | The check of the project |
| `compose.yaml` | Names, ports and folders of the containers |
| `docker-bake.hcl` | Builds the three sizes at once: `docker buildx bake` |
| `.devcontainer/` | VS Code: extensions and settings |
| `tests/` | Opens each library of the image |

## Decisions

- **The libraries are in `/opt/venv`**, outside `/workspace`, so your folder does not hide them.
- **The container lives as long as the kernel**: if the kernel stops, Docker starts it again.
- **Ports are open only on your computer** (`127.0.0.1`): anyone who reaches a kernel can run code.
- **You are not root**, but you can use `sudo` without a password. This is a workshop, not an image to publish.
- **CPU versions of PyTorch**: those for graphics cards add gigabytes that a container without a card cannot use.
- **The version of the extensions of Oh My Zsh is fixed**; Oh My Zsh itself is the latest when the image is built.
