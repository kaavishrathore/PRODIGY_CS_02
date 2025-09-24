from PIL import Image
import os
def encrypt_image(image_path, key, output_path):
    try:
        img = Image.open(image_path)
        encrypted_img = Image.new(img.mode, img.size)
        width, height = img.size
        for x in range(width):
            for y in range(height):
                pixel = img.getpixel((x, y))
                encrypted_pixel = tuple(value ^ key for value in pixel)
                encrypted_img.putpixel((x, y), encrypted_pixel)
        encrypted_img.save(output_path)
    except FileNotFoundError:
        print(f"Error: The file at {image_path} was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def decrypt_image(image_path, key, output_path):
    encrypt_image(image_path, key, output_path)

if __name__ == "__main__":
    input_image = "photo.png"
    encrypted_image = "encrypted_image.png"
    decrypted_image = "decrypted_image.png"
    encryption_key = 123
    
    if not os.path.exists(input_image):
        print(f"Input image '{input_image}' not found. Please place a sample image in the same directory.")
    else:
        encrypt_image(input_image, encryption_key, encrypted_image)
        decrypt_image(encrypted_image, encryption_key, decrypted_image)