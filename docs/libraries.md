# Libraries

The list is in [pyproject.toml](../pyproject.toml), one group per image; each group contains the previous one. The
exact versions, also of the libraries that others need, are in [uv.lock](../uv.lock).

## Add or remove a library

For yourself, until the container is rebuilt:

```bash
uv pip install name
```

For good, inside the container:

```bash
uv add --no-sync --group normal name        # or: uv remove --no-sync --group normal name
```

Then rebuild from your computer with `docker compose up -d --build`. Commit `pyproject.toml` and `uv.lock` together.

## Update everything

```bash
uv lock --upgrade
```

Rebuild, then run the check described in [Contributing](../CONTRIBUTING.md).

## Why these

A library is in the list when many analyses need it, it is maintained, it works with all the others on both Intel/AMD and ARM,
and no other in the list does the same job.

| Instead of | There is | Why |
| --- | --- | --- |
| black, isort, pylint | ruff | One quick tool for the three jobs |
| poetry, requirements files | uv | Locked versions, much quicker |
| requests, aiohttp | httpx | Both styles, normal and async |
| pypdf, pdfminer, tabula-py | pdfplumber, PyMuPDF | Tabula also needed Java |
| docx2python | python-docx | Reads and writes |
| ydata-profiling, great-expectations | pandera, Data Wrangler in VS Code | Lighter; checks written as code |
| bokeh, altair, dash | plotly, streamlit | One way for charts, one for apps |
| Flask, Django, tornado | FastAPI | The most used for models and data |
| lime | shap | Lime is not maintained any more |
| nltk, textblob, gensim, flair | spaCy, sentence-transformers, transformers | More accurate, maintained |
| marshmallow | pydantic | Already needed by FastAPI |
| pydub | soundfile, librosa | Exact data as arrays |
| ray, dagster, redis, PyMySQL, tsfresh | – | Too specific: add them when needed |
| Kivy, wxPython, PyQt6, customtkinter | – | The container has no screen |
| llama-cpp-python, autoawq, txtai | – | Slow to compile, or need a graphics card |

New: polars, DuckDB, httpx, pydantic, pandera, pdfplumber, accelerate, datasets, sentence-transformers, torchvision,
imbalanced-learn, umap-learn, geopandas, librosa, soundfile, OpenCV and scikit-image. LangChain moved from `normal` to `large`.

Some removed names are still installed because others need them (requests, joblib, psutil, keras, cryptography): you
can import them, but they may disappear with an update.

## Limits found while locking the versions

| Limit | Why |
| --- | --- |
| pyarrow below 27 | asked by MLflow |
| h5py below 3.15 | asked by TensorFlow |
| spyder-kernels 3.1 | 3.2 is still an alpha |
| no NVIDIA NCCL (300 MB) | only for training on several graphics cards; XGBoost works without it |
| no statsforecast | it does not support pandas 3 |
