from PIL import Image
from utils import text_to_binary

DELIMITER = '1111111111111110'

def encode_image(image_path, secret_text, output_path):
    img = Image.open(image_path)
    img = img.convert("RGB")
    pixels = img.load()

    binary_text = text_to_binary(secret_text) + DELIMITER
    data_index = 0

    for y in range(img.height):
        for x in range(img.width):
            if data_index >= len(binary_text):
                img.save(output_path)
                print("✅ Message encoded successfully.")
                return

            r, g, b = pixels[x, y]

            r = (r & ~1) | int(binary_text[data_index])
            data_index += 1

            if data_index < len(binary_text):
                g = (g & ~1) | int(binary_text[data_index])
                data_index += 1

            if data_index < len(binary_text):
                b = (b & ~1) | int(binary_text[data_index])
                data_index += 1

            pixels[x, y] = (r, g, b)

    img.save(output_path)

if __name__ == "__main__":
    encode_image(
        image_path="../images/input.png",
        secret_text="Dont worry, be happy! and this is a secret message.",
        output_path="../images/stego.png"
    )
