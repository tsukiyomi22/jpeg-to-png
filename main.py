import os
from PIL import Image

def convert_jpeg_to_png(input_file: str, output_file: str) -> None:
    """
    Converts a JPEG image to PNG format.

    Args:
        input_file (str): The path to the input JPEG file.
        output_file (str): The path to the output PNG file.

    Raises:
        FileNotFoundError: If the input file does not exist.
        OSError: If an error occurs during conversion.
    """
    try:
        # Open the input image using PIL
        with Image.open(input_file) as img:
            # Convert the image to PNG format and save it
            img.save(output_file, 'PNG')
    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found.")
    except OSError as e:
        print(f"Error: Failed to convert image - {e}")

def main() -> None:
    """
    Main entry point for the script.
    """
    if __name__ == "__main__":
        # Example usage
        input_file = "input.jpg"
        output_file = "output.png"

        # Convert JPEG to PNG
        convert_jpeg_to_png(input_file, output_file)

if __name__ == "__main__":
    main()