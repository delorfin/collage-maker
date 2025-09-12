# Collage Maker

A simple Python script to create a collage (mosaic / Pinterest-style layout) from all images in a folder.

## Installation

Make sure you have Python 3 installed, then install dependencies:

```bash
pip install pillow pillow-avif-plugin
```

## Usage

Run the script in a folder with images (**PNG, JPG, JPEG, WEBP, AVIF**):

```bash
python3 collage-maker.py
```

### Options

* `--resize` → scale images to fit a fixed-width grid (Pinterest style).
* `--equalize-columns` → resize all images to the width of the smallest one.
* `--shuffle` → randomize image order (default is file order).
* `--columns` → specify number of columns (default: 4, use 'all' for one column per image).

### Examples

```bash
# Make collage from current directory, keep original sizes
python3 collage-maker.py

# Use images from a different folder, with multiple options
python3 collage-maker.py /path/to/images --resize --shuffle
```

The resulting collage is saved as `collage.jpg` in the working directory.