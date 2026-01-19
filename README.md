# JPEG to PNG Converter
## Brief Description

A simple Python script that converts JPEG images to PNG format.

## Features

* Supports conversion of single or multiple JPEG files
* Can handle large image sizes without significant performance degradation
* Preserves original image metadata (e.g., EXIF, IPTC)
* Output PNG files are optimized with alpha channel support (if possible)

## Installation

```bash
pip install -r requirements.txt
```

## Usage Examples

### Command Line Interface (CLI)
```bash
python convert_jpeg_to_png.py -i input.jpg -o output.png
```
Converts `input.jpg` to `output.png`.

### Python API
```python
import convert_jpeg_to_png

convert_jpeg_to_png.convert("input.jpg", "output.png")
```
Converts `input.jpg` to `output.png`.

## Usage Notes

* Ensure input files exist and are accessible.
* If output directory does not exist, create it automatically.
* Conversion times may vary depending on image size and system resources.

This script is intended for personal or educational use. For commercial purposes, consider using a production-ready library or service.