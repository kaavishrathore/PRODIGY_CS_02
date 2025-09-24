# PRODIGY_CS_02 – Image Encryption with XOR Pixel Manipulation

## Project Overview
This project is a small Python tool that hides and restores an image by applying a bitwise XOR operation to every pixel.  
The same numeric key is used for both encryption and decryption.

## Features
- Encrypts an image by XOR-ing each RGB value with a key
- Decrypts the encrypted image using the same key
- Works with PNG files for lossless results
- Uses only the Pillow library

## How It Works
1. Place an input image in the same folder (e.g. `sample_image.png`).
2. Run the program:
3. The script creates:
- `encrypted_image.png` → scrambled colors  
- `decrypted_image.png` → restored original
4. Because XOR is reversible, running encryption again with the same key recovers the image.

## Example
Key used in testing: `123`

## Tech Used
- Python
- Pillow (PIL)

## Repository Info
Created as part of my **Cyber Security Internship at Prodigy InfoTech**  
Track Code: CS  
Task: 02 – Pixel Manipulation for Image Encryption
