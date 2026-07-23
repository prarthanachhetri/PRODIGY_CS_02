from PIL import Image

# Encrypt Image
def encrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            # Add key to each pixel value (mod 256)
            pixels[x, y] = (
                (r + key) % 256,
                (g + key) % 256,
                (b + key) % 256
            )

    img.save(output_image)
    print("Image encrypted successfully!")
    print("Saved as:", output_image)


# Decrypt Image
def decrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            # Subtract key from each pixel value (mod 256)
            pixels[x, y] = (
                (r - key) % 256,
                (g - key) % 256,
                (b - key) % 256
            )

    img.save(output_image)
    print("Image decrypted successfully!")
    print("Saved as:", output_image)


# Main Program
print("=== Image Encryption Tool ===")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Enter your choice (1/2): ")

input_file = input("Enter input image filename: ")
output_file = input("Enter output image filename: ")
key = int(input("Enter encryption key (0-255): "))

if choice == "1":
    encrypt_image(input_file, output_file, key)

elif choice == "2":
    decrypt_image(input_file, output_file, key)

else:
    print("Invalid choice!")