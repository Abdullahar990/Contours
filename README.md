# Contours with OpenCV

Thresholds a photo, finds the contours and draws a green box around each one.

**More:** https://m-abdullah-ab.vercel.app/notebooks

![Saved output of the notebook](output.png)

## Run it

```sh
pip install -r requirements.txt jupyter
jupyter notebook Contours.ipynb
```

Tests: `pip install pytest ipykernel nbclient`, then `pytest`. They run the notebook's code cells and check the results.

## Input image

`coins.png` is `skimage.data.coins()` from [scikit-image](https://scikit-image.org/): Greek coins from the Brooklyn Museum collection, with no known copyright restrictions. It replaces the original input `birds.jpeg`, which was not in the repo.

## Limits

- The notebook finds all 24 coins. Its threshold window and opening size were chosen for this image and will need changing for others.
