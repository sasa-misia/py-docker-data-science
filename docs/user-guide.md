# User guide

## Where to put your files

Work in `scripts/`, `notebooks/` and `data/`: git ignores them, so your work stays yours. The whole folder is shared
with the container, where it is called `/workspace`: every change is on your computer at once.

## Choose the size

Copy `.env.example` to `.env` and change `VARIANT`:

| Size | For | Space on disk |
| --- | --- | --- |
| `small` | Tables, statistics, charts, notebooks | about 2.4 GB |
| `normal` | Also models, documents, databases, web apps | 3.8 GB |
| `large` | Also deep learning, language models, audio, images, big data | about 10 GB |

Then `docker compose up -d --build`. Measured in December 2026 on an Intel/AMD computer. PyTorch and TensorFlow use only the processor.

On Linux, if `id -u` is not 1000, set `USER_UID` and `USER_GID` too, or the files will have the wrong owner.

## VS Code

**Reopen in Container** installs the extensions by itself:

- **Debug**: open a `.py` file and press `F5`. Values appear next to the code and in *Variables*; right-click a table →
  *View Value in Data Wrangler*. Try it on `examples/check_environment.py`.
- **Notebooks**: choose the kernel `/opt/venv/bin/python`. The *Variables* button lists all of them.
- **CSV**: coloured columns, or a table with *Edit csv*. **JSON**, YAML, TOML and Markdown are formatted when you save.
- **Word, Excel, PowerPoint, PDF, pictures**: click on the file for a preview.

## Spyder

1. `docker compose up -d`
2. In Spyder: *Consoles* → *New console for an existing kernel* (or *Connect to an existing kernel*).
3. Choose `kernel/spyder-kernel-connection.json`.

Spyder must be compatible with the version of `spyder-kernels` in [uv.lock](../uv.lock); if it is not, it says which one it wants.
The file changes at each start: connect again after a restart.

## JupyterLab in the browser

`docker compose --profile lab up` and open the address with `127.0.0.1:8900` and its token. Add `-d` to leave the
terminal free, then find the address with `docker compose logs jupyterlab`.

## Terminal

```bash
docker compose exec python zsh     # enter
docker compose logs python         # what happened
docker compose down                # stop and remove the containers, not your files
```

## Names

| What | Name |
| --- | --- |
| Services | `python`, `jupyterlab` |
| Containers | `python-ds`, `python-ds-lab` |
| Images | `python-ds:small`, `python-ds:normal`, `python-ds:large` |
| Ports | 8888–8892 kernel, 8900 JupyterLab: only from your computer |

## Coming from version 1

The names changed, so remove the old containers with `docker compose down` **before** updating, or later from Docker Desktop. The old
images can be deleted too: they are not used any more.

## Problems

| Problem | Solution |
| --- | --- |
| *port is already allocated* | Another program uses it: stop it, or change the first number of `ports` in `compose.yaml` |
| The container restarts again and again | `docker compose logs python` says why |
| A library is missing | [Add it](libraries.md#add-or-remove-a-library) |
| Files belong to another user (Linux) | See [Choose the size](#choose-the-size) |
