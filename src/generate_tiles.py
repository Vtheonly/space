import os
import math
from PIL import Image



SOURCE_IMAGE_PATH = "my_large_image.jpg"  
OUTPUT_DIRECTORY = "image_tiles"         
TILE_SIZE = 256                          
OUTPUT_FORMAT = "jpeg"                   
JPG_QUALITY = 85                         


Image.MAX_IMAGE_PIXELS = None

def create_tile_pyramid(image_path, output_dir):
    """
    Takes a source image and generates a multi-level tiled image pyramid.
    """
    print(f"Starting tile generation for: {image_path}")

    try:
        source_image = Image.open(image_path)
    except FileNotFoundError:
        print(f"ERROR: Source image not found at '{image_path}'")
        return
    except Exception as e:
        print(f"ERROR: Could not open image. Reason: {e}")
        return

    
    original_width, original_height = source_image.size
    print(f"Source image dimensions: {original_width} x {original_height}")

    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created output directory: {output_dir}")

    
    
    
    max_dimension = max(original_width, original_height)
    num_levels = math.ceil(math.log2(max_dimension / TILE_SIZE)) + 1
    print(f"Calculated {num_levels} zoom levels.")
import os
import math
from PIL import Image

SOURCE_IMAGE_PATH = "my_large_image.jpg"
OUTPUT_DIRECTORY = "image_tiles"
TILE_SIZE = 256
OUTPUT_FORMAT = "jpeg"
JPG_QUALITY = 85

Image.MAX_IMAGE_PIXELS = None

def create_tile_pyramid(image_path, output_dir):
    """Takes a source image and generates a multi-level tiled image pyramid."""
    print(f"Starting tile generation for: {image_path}")

    try:
        source_image = Image.open(image_path)
    except FileNotFoundError:
        print(f"ERROR: Source image not found at '{image_path}'")
        return
    except Exception as e:
        print(f"ERROR: Could not open image. Reason: {e}")
        return

    original_width, original_height = source_image.size
    print(f"Source image dimensions: {original_width} x {original_height}")

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created output directory: {output_dir}")

    max_dimension = max(original_width, original_height)
    num_levels = math.ceil(math.log2(max_dimension / TILE_SIZE)) + 1
    print(f"Calculated {num_levels} zoom levels.")

    current_image = source_image

    for level in range(num_levels - 1, -1, -1):
        level_width = int(original_width / (2**(num_levels - 1 - level)))
        level_height = int(original_height / (2**(num_levels - 1 - level)))
        print(f"\nProcessing Level {level} (Dimensions: {level_width}x{level_height})...")

        resized_image = source_image.resize((level_width, level_height), Image.Resampling.LANCZOS)

        level_dir = os.path.join(output_dir, str(level))
        if not os.path.exists(level_dir):
            os.makedirs(level_dir)

        for y in range(0, level_height, TILE_SIZE):
            for x in range(0, level_width, TILE_SIZE):
                box = (x, y, min(x + TILE_SIZE, level_width), min(y + TILE_SIZE, level_height))
                tile = resized_image.crop(box)
                tile_col = x // TILE_SIZE
                tile_row = y // TILE_SIZE
                tile_filename = f"{tile_col}_{tile_row}.{OUTPUT_FORMAT}"
                tile_path = os.path.join(level_dir, tile_filename)

                if OUTPUT_FORMAT == "jpeg":
                    tile.save(tile_path, quality=JPG_QUALITY)
                else:
                    tile.save(tile_path)

    print("\n✅ Tile generation complete!")

if __name__ == "__main__":
    create_tile_pyramid(SOURCE_IMAGE_PATH, OUTPUT_DIRECTORY)
