"""Smallest program that proves tables, models and charts work: writes data/example.png."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # no screen in the container

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

OUTPUT = Path("data/example.png")


def main() -> None:
    random = np.random.default_rng(seed=0)
    table = pd.DataFrame({"x": np.linspace(0, 10, 50)})
    table["y"] = 2 * table["x"] + 1 + random.normal(size=len(table))
    # set a breakpoint here: open `table` in Data Wrangler from the Variables panel
    model = LinearRegression().fit(table[["x"]], table["y"])

    axes = table.plot.scatter(x="x", y="y")
    axes.plot(table["x"], model.predict(table[["x"]]), color="tab:orange")
    OUTPUT.parent.mkdir(exist_ok=True)
    plt.savefig(OUTPUT)
    print(f"slope {model.coef_[0]:.2f}, chart in {OUTPUT}")


if __name__ == "__main__":
    main()
