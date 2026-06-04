# Image_processing

Image processing experiments and examples.

## Setup

Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

If you need GPU-enabled PyTorch, install it separately (see https://pytorch.org).

## Run example

Place an image `test.jpg` (or pass a path) and run:

```bash
python example.py path/to/image.jpg
```

This produces `output_blur.png` and `histogram.png` in the working directory.

