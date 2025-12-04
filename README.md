# PRODIGY_CY_02

PRODIGY CYBER SECURITY INTERNSHIP – TASK 02
Pixel Manipulation for Image Encryption
📌 Objective

Build an image encryption tool using pixel manipulation methods that allow:
Encrypting an image
Decrypting it back to original
Using a numeric key for reversible transformation

🔧 Features
Works with PNG/JPG images
Lossless encryption using XOR operation
Decrypted image matches original exactly
CLI-based tool
Beginner-friendly

📂 Files Included
File	Description
Pixel_Manipulation.py	Main encryption/decryption script
test.png	Sample input image
encrypted.png	Encrypted output image
decrypted.png	Decrypted restored image

▶ How to Run

Install Pillow:
pip install pillow

Run the program:
python Pixel_Manipulation.py

Choose option:
1. Encrypt Image  
2. Decrypt Image


Enter:
Input image path
Output image name
Key (0–255)

🖥 Example Output
=== Pixel Manipulation Image Encryption Tool ===
1. Encrypt Image
2. Decrypt Image

Enter your choice: 1
Enter input image: test.png
Enter output image: encrypted.png
Enter key: 15

[+] Encrypted image saved as: encrypted.png
🖼 Expected Results
Stage	Description
Original	Normal image
Encrypted	Scrambled / distorted (expected)
Decrypted	Looks identical to original
