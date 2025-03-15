from PIL import Image
from utils import binary_to_text

DELIMITER = '1111111111111110'

def decode_image(image_path):
    img = Image.open(image_path)
    img = img.convert("RGB")
    pixels = img.load()

    binary_data = ""

    for y in range(img.height):
        for x in range(img.width):
            r, g, b = pixels[x, y]
            binary_data += str(r & 1)
            binary_data += str(g & 1)
            binary_data += str(b & 1)

    message_binary = binary_data.split(DELIMITER)[0]
    return binary_to_text(message_binary)

if __name__ == "__main__":
    message = decode_image("../images/stego.png")
    print("🔍 Decoded Message:", message)
