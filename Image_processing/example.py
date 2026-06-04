#!/usr/bin/env python3
"""
example.py — minimal image-processing example

Loads an image, converts to grayscale, applies a blur, and writes outputs.
"""
from PIL import Image, ImageFilter
import numpy as np
import matplotlib.pyplot as plt
import sys


def main(path=None):
    path = path or "test.jpg"
    im = Image.open(path).convert("L")
    blurred = im.filter(ImageFilter.GaussianBlur(radius=2))
    blurred.save("output_blur.png")
    arr = np.array(blurred)
    plt.figure()
    plt.hist(arr.ravel(), bins=256)
    plt.title("Pixel intensity histogram")
    plt.savefig("histogram.png")
    print("Saved output_blur.png and histogram.png")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
