from PIL import Image, ImageDraw, ImageFont
import os

def generate_meme(template_path: str, text: str):
    """
    Generates a meme by adding text to a template image.

    Args:
        template_path (str): The file path to the template image.
        text (str): The caption to write on the meme.

    Returns:
        PIL.Image.Image: The final meme as a Pillow Image object, or None if an error occurs.
    """
    # Define font_path at the beginning of the try block
    font_path = os.path.join("fonts", "Inter-Bold.ttf")

    try:
        # 1. Open the template image
        img = Image.open(template_path)
        draw = ImageDraw.Draw(img)

        # 2. Load the font
        # Adjust font size dynamically based on image width
        # Calculate font size dynamically, but with sensible limits
        base_font_size = int(img.width / 15)
        min_font_size = 20
        max_font_size = 150
        font_size = max(min_font_size, min(base_font_size, max_font_size)) # Clamps the value
        font = ImageFont.truetype(font_path, size=font_size)

        # 3. Prepare the text
        caption = text.upper()

        # 4. Calculate text position to center it
        x = img.width / 2
        y = img.height - font_size * 1.5

        # 5. Draw the text on the image
        draw.text(
            (x, y),
            caption,
            font=font,
            fill="white",
            stroke_width=int(font_size / 10),
            stroke_fill="black",
            anchor="ms",
            align="center"
        )

        return img

    except FileNotFoundError:
        # This is a much safer error message.
        print(f"ERROR: A file was not found.")
        print(f"Please check that the template exists at: {template_path}")
        print(f"And the font exists at: {font_path}")
        return None
    except Exception as e:
        print(f"An error occurred during meme generation: {e}")
        return None


# --- TESTING BLOCK ---
# This block will only run when you execute `python meme_generator.py` directly
if __name__ == "__main__":
    print("Testing meme_generator.py...")
    
    # --- THIS IS THE CORRECTED WAY TO BUILD THE PATH ---
    # Get the directory where this script is located
    script_dir = os.path.dirname(__file__)
    
    # !! IMPORTANT: Change 'drake.jpg' to the exact name of your test file !!
    test_template_filename = "meme2.jpg" 
    
    # Safely join the paths together
    test_template_path = os.path.join(script_dir, "templates", test_template_filename)

    # Create a test meme
    test_image = generate_meme(
        template_path=test_template_path,
        text="When the code works\n\nAfter fixing the errors"
    )

    # If the meme was created successfully, save it
    if test_image:
        output_path = os.path.join(script_dir, "test_output.png")
        test_image.save(output_path)
        print(f"Test successful! Check for a file named '{os.path.basename(output_path)}'.")