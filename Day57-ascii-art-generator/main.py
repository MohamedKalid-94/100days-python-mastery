# Day 57 - ASCII Art Generator
# Concept: Review Project - a fun project combining string manipulation
# (Day01/Day08's string methods), nested loops, and a third-party library
# for converting text into ASCII banners, plus a from-scratch image-to-ASCII
# converter to show what's actually happening "under the hood".

# Requires: pip install pyfiggle art pillow  (art and pillow used below)

# ============================================================
# Part 1: Text-to-ASCII banners using the 'art' library
# ============================================================
from art import text2art, tprint

print("--- Simple text banner ---")
banner = text2art("PYTHON")
print(banner)

print("--- Using a specific font ---")
banner_block = text2art("Day 57", font="block")
print(banner_block)

# --- tprint() prints directly, without needing to store it first ---
print("--- Using tprint() directly ---")
tprint("100 Days", font="small")


# ============================================================
# Part 2: A simple FROM-SCRATCH ASCII art generator (no library)
# ============================================================
# This shows the actual logic behind ASCII art - useful to understand,
# even though real projects would usually just use the 'art' library above.

# --- Building letters manually using nested strings ---
ASCII_LETTERS = {
    "A": [
        " A ",
        "A A",
        "AAA",
        "A A",
        "A A",
    ],
    "H": [
        "H H",
        "H H",
        "HHH",
        "H H",
        "H H",
    ],
    "I": [
        "III",
        " I ",
        " I ",
        " I ",
        "III",
    ],
}


def generate_simple_ascii(word):
    word = word.upper()

    # --- Checking every letter is supported BEFORE trying to build anything ---
    for letter in word:
        if letter not in ASCII_LETTERS and letter != " ":
            print(f"Letter '{letter}' not supported in this simple generator.")
            return

    # --- Building the art ROW BY ROW (5 rows tall), not letter by letter ---
    # This is the key trick: for each of the 5 rows, go through EVERY letter
    # and grab that letter's version of THIS row, then join them together.
    for row in range(5):
        line = ""
        for letter in word:
            if letter == " ":
                line += "    "   # a blank gap for spaces
            else:
                line += ASCII_LETTERS[letter][row] + " "
        print(line)


print("\n--- From-scratch ASCII generator (limited letters: A, H, I) ---")
generate_simple_ascii("HI")


# ============================================================
# Part 3: Converting an IMAGE into ASCII art using Pillow
# ============================================================
from PIL import Image

# --- Characters ordered from darkest to lightest - used to represent brightness ---
ASCII_CHARS = "@%#*+=-:. "


def image_to_ascii(image_path, width=80):
    try:
        image = Image.open(image_path)
    except FileNotFoundError:
        return f"Image '{image_path}' not found."

    # --- Resizing while keeping the aspect ratio, adjusted for character shape ---
    # Characters are taller than they are wide, so we compress the height a bit
    aspect_ratio = image.height / image.width
    new_height = int(aspect_ratio * width * 0.55)
    image = image.resize((width, new_height))

    # --- Converting to grayscale - we only need BRIGHTNESS, not color ---
    image = image.convert("L")

    ascii_str = ""
    pixels = image.getdata()   # a flat sequence of brightness values (0-255)

    for pixel_value in pixels:
        # --- Mapping brightness (0-255) to an index in ASCII_CHARS ---
        index = pixel_value * (len(ASCII_CHARS) - 1) // 255
        ascii_str += ASCII_CHARS[index]

    # --- Splitting the flat string back into rows matching the image width ---
    ascii_lines = [ascii_str[i:i + width] for i in range(0, len(ascii_str), width)]
    return "\n".join(ascii_lines)


# --- Creating a simple test image so this part actually has something to convert ---
test_image = Image.new("RGB", (100, 100), color="white")
for x in range(100):
    for y in range(100):
        # a simple gradient, dark on the left, light on the right
        brightness = int((x / 100) * 255)
        test_image.putpixel((x, y), (brightness, brightness, brightness))

test_image.save("test_gradient.png")

print("\n--- Image-to-ASCII conversion (test gradient image) ---")
result = image_to_ascii("test_gradient.png", width=60)
print(result)


# ============================================================
# Interactive part: convert your own text or image
# ============================================================
print("\n--- Try it yourself ---")
choice = input("Convert (1) text banner or (2) an image? Enter 1 or 2: ")

if choice == "1":
    user_text = input("Enter text to convert: ")
    print(text2art(user_text))
elif choice == "2":
    image_path = input("Enter the path to an image file: ")
    print(image_to_ascii(image_path))
else:
    print("Invalid choice.")