# Pixel to GeoJSON Extractor

A Python application that extracts pixel data from images and converts them to GeoJSON format, including color information for each pixel.

## Features

- 🖼️ **Image Processing**: Reads various image formats (JPEG, PNG, etc.)
- 🎨 **Color Extraction**: Extracts RGB values, hex codes, and color names for each pixel
- 🗺️ **GeoJSON Output**: Converts pixel data to standard GeoJSON format
- 📊 **Color Analysis**: Provides color distribution statistics
- 🔍 **Detailed Metadata**: Includes image dimensions and processing information

## Requirements

- Python 3.7+
- OpenCV (`opencv-python`)
- NumPy

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/demo1.git
cd demo1
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```python
from pixel_to_geojson import extract_pixel_data_to_geojson

# Extract pixel data from an image
geojson_data = extract_pixel_data_to_geojson(
    image_path="path/to/your/image.jpg",
    output_path="output.geojson"
)
```

### Command Line

```bash
python pixel_to_geojson.py
```

The script will process the image specified in the code and generate a GeoJSON file with all pixel data.

## Output Format

The generated GeoJSON contains:

- **Features**: Each pixel as a Point feature
- **Coordinates**: [x, y] pixel position
- **Properties**:
  - `pixel_x`, `pixel_y`: Pixel coordinates
  - `color_rgb`: RGB color values [r, g, b]
  - `color_hex`: Hexadecimal color code
  - `color_name`: Basic color classification
- **Metadata**: Image dimensions and processing information

## Example Output

```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "geometry": {
        "type": "Point",
        "coordinates": [0, 0]
      },
      "properties": {
        "pixel_x": 0,
        "pixel_y": 0,
        "color_rgb": [113, 135, 185],
        "color_hex": "#7187b9",
        "color_name": "blue"
      }
    }
  ],
  "metadata": {
    "image_path": "image.jpeg",
    "image_width": 1200,
    "image_height": 965,
    "total_pixels": 1158000
  }
}
```

## Color Classification

The script classifies colors into basic categories:
- Red, Green, Blue
- Yellow, Magenta, Cyan
- White, Black
- Mixed (for complex colors)

## Use Cases

- **Computer Vision Analysis**: Extract and analyze pixel-level data
- **GIS Applications**: Convert raster images to vector format
- **Color Analysis**: Study color distribution in images
- **Data Visualization**: Create interactive maps from image data
- **Machine Learning**: Prepare pixel data for training models

## Files

- `pixel_to_geojson.py`: Main script for pixel extraction
- `main.py`: Basic OpenCV import test
- `requirements.txt`: Python dependencies
- `README.md`: This documentation

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this tool.

## Author

Created as a demonstration of OpenCV and GeoJSON integration for image processing and geospatial data conversion.
