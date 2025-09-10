import cv2
import numpy as np
import json
from typing import List, Dict, Any

def extract_pixel_data_to_geojson(image_path: str, output_path: str = None) -> Dict[str, Any]:
    """
    Extract pixel data from an image and convert to GeoJSON format.
    
    Args:
        image_path: Path to the input image
        output_path: Optional path to save the GeoJSON file
    
    Returns:
        GeoJSON dictionary containing pixel data and colors
    """
    
    # Read the image
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Could not load image from {image_path}")
    
    # Convert BGR to RGB (OpenCV uses BGR by default)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    height, width, channels = img_rgb.shape
    
    # Create GeoJSON structure
    geojson = {
        "type": "FeatureCollection",
        "features": []
    }
    
    print(f"Processing image: {width}x{height} pixels")
    print("Extracting pixel data...")
    
    # Process each pixel
    for y in range(height):
        for x in range(width):
            # Get pixel color (RGB values)
            r, g, b = img_rgb[y, x]
            
            # Convert RGB to hex color
            hex_color = f"#{r:02x}{g:02x}{b:02x}"
            
            # Create a point feature for each pixel
            # Note: In GeoJSON, coordinates are [longitude, latitude]
            # We'll use pixel coordinates as [x, y] for simplicity
            feature = {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [x, y]  # [x, y] coordinates
                },
                "properties": {
                    "pixel_x": x,
                    "pixel_y": y,
                    "color_rgb": [int(r), int(g), int(b)],
                    "color_hex": hex_color,
                    "color_name": get_color_name(r, g, b)
                }
            }
            
            geojson["features"].append(feature)
    
    # Add metadata
    geojson["metadata"] = {
        "image_path": image_path,
        "image_width": width,
        "image_height": height,
        "total_pixels": width * height,
        "channels": channels
    }
    
    # Save to file if output path is provided
    if output_path:
        with open(output_path, 'w') as f:
            json.dump(geojson, f, indent=2)
        print(f"GeoJSON saved to: {output_path}")
    
    return geojson

def get_color_name(r: int, g: int, b: int) -> str:
    """
    Get a basic color name based on RGB values.
    """
    # Simple color classification
    if r > 200 and g > 200 and b > 200:
        return "white"
    elif r < 50 and g < 50 and b < 50:
        return "black"
    elif r > g and r > b:
        return "red"
    elif g > r and g > b:
        return "green"
    elif b > r and b > g:
        return "blue"
    elif r > 150 and g > 150 and b < 100:
        return "yellow"
    elif r > 150 and g < 100 and b > 150:
        return "magenta"
    elif r < 100 and g > 150 and b > 150:
        return "cyan"
    else:
        return "mixed"

def create_sample_image(output_path: str = "sample_image.png"):
    """
    Create a sample image for testing.
    """
    # Create a 10x10 sample image with different colors
    img = np.zeros((10, 10, 3), dtype=np.uint8)
    
    # Fill with different colors
    img[0:3, 0:3] = [255, 0, 0]    # Red
    img[0:3, 3:6] = [0, 255, 0]    # Green
    img[0:3, 6:10] = [0, 0, 255]   # Blue
    img[3:6, 0:3] = [255, 255, 0]  # Yellow
    img[3:6, 3:6] = [255, 0, 255]  # Magenta
    img[3:6, 6:10] = [0, 255, 255] # Cyan
    img[6:10, 0:5] = [128, 128, 128] # Gray
    img[6:10, 5:10] = [255, 255, 255] # White
    
    cv2.imwrite(output_path, img)
    print(f"Sample image created: {output_path}")
    return output_path

def main():
    """
    Main function to demonstrate pixel extraction to GeoJSON.
    """
    print("=== Pixel to GeoJSON Extractor ===")
    
    # Use the user's specific image
    image_path = r"C:\Users\TCARE\Pictures\image.jpeg"
    output_path = "pixel_data.geojson"  # Output will be saved in current directory (C:\Users\TCARE\Demo)
    
    print(f"Input image: {image_path}")
    print(f"Output GeoJSON: {output_path}")
    print(f"Output location: C:\\Users\\TCARE\\Demo\\{output_path}")
    
    try:
        # Extract pixel data to GeoJSON
        geojson_data = extract_pixel_data_to_geojson(
            image_path=image_path,
            output_path=output_path
        )
        
        print(f"\nExtraction complete!")
        print(f"Total pixels processed: {len(geojson_data['features'])}")
        print(f"Image dimensions: {geojson_data['metadata']['image_width']}x{geojson_data['metadata']['image_height']}")
        
        # Show first few pixels as example
        print("\nFirst 5 pixels:")
        for i, feature in enumerate(geojson_data['features'][:5]):
            props = feature['properties']
            print(f"  Pixel {i+1}: ({props['pixel_x']}, {props['pixel_y']}) - {props['color_hex']} ({props['color_name']})")
        
        # Show color statistics
        colors = [f['properties']['color_name'] for f in geojson_data['features']]
        color_counts = {}
        for color in colors:
            color_counts[color] = color_counts.get(color, 0) + 1
        
        print(f"\nColor distribution:")
        for color, count in color_counts.items():
            print(f"  {color}: {count} pixels")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
