from PIL import Image

def encrypt_image(input_path, output_path, key):
    img = Image.open(input_path).convert("RGB")
    width, height = img.size
    pixels = img.load()

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            # simple mathematical operation (encryption)
            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_path)
    print(f"[+] Encrypted image saved as: {output_path}")


def decrypt_image(input_path, output_path, key):
    img = Image.open(input_path).convert("RGB")
    width, height = img.size
    pixels = img.load()

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            # reverse operation (decryption)
            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_path)
    print(f"[+] Decrypted image saved as: {output_path}")


def main():
    print("=== Pixel Manipulation Image Encryption Tool ===")
    print("1. Encrypt Image")
    print("2. Decrypt Image")

    choice = input("Enter your choice (1/2): ").strip()

    input_path = input("Enter input image path (e.g. input.png): ").strip()
    output_path = input("Enter output image path (e.g. output.png): ").strip()

    try:
        key = int(input("Enter numeric key (e.g. 10): ").strip())
    except ValueError:
        print("[-] Key must be an integer.")
        return

    if choice == "1":
        encrypt_image(input_path, output_path, key)
    elif choice == "2":
        decrypt_image(input_path, output_path, key)
    else:
        print("[-] Invalid choice. Use 1 or 2 only.")


if __name__ == "__main__":
    main()
