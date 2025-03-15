# 🔐 LSB Image Steganography

A Python-based implementation of Least Significant Bit (LSB) image steganography
to securely hide secret text messages inside RGB images without visible distortion.

## 📌 Features
- Hides text inside images using LSB manipulation
- Supports RGB images
- No visible change in image quality
- Simple encode and decode workflow

## 🧠 How It Works
- Converts secret text to binary
- Embeds binary data into the LSB of RGB pixel values
- Uses a delimiter to mark message termination
- Extracts and reconstructs the hidden message during decoding

## 🛠 Technologies Used
- Python
- Pillow (PIL)
- Digital Image Processing
- Binary Manipulation

## 📂 Command to run the project

- python3 encode.py

- python3 decode.py
