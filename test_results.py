import json
import os
from pathlib import Path

import matplotlib
import pytest

matplotlib.use("Agg")
import cv2
import numpy as np

HERE = Path(__file__).parent


@pytest.fixture(scope="module")
def nb():
    """Runs the notebook's own code cells and returns its variables."""
    os.chdir(HERE)
    names = {}
    for cell in json.loads((HERE / "Contours.ipynb").read_text())["cells"]:
        if cell["cell_type"] == "code":
            exec("".join(cell["source"]), names)
    return names


def test_every_coin_is_found(nb):
    assert len(nb["contours"]) == 24


def test_copy_is_an_untouched_image(nb):
    assert np.array_equal(nb["Image2"], cv2.imread("coins.png", cv2.IMREAD_COLOR_RGB))
