from PIL import Image
import os
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad

# Ensure necessary directories exist
def ensure_folder(folder):
    if not os.path.exists(folder):
        os.makedirs(folder)

# Compress image to target size (5KB of our case)
def compress_image(input_path, output_path, target_kb=5):
    img = Image.open(input_path)
    img.thumbnail((128, 128))
    quality = 85
    while True:
        img.save(output_path, format="JPEG", quality=quality, optimize=True)
        size_kb = os.path.getsize(output_path) / 1024
        if size_kb <= target_kb or quality <= 10:
            break
        quality -= 5
    print(f"Compressed size: {size_kb:.2f} KB (quality={quality})")
    return output_path

# Encrypt file using AES
def encrypt_file(input_file, encrypted_file, key):
    key = key.ljust(32, '0')[:32].encode()
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    with open(input_file, 'rb') as f:
        data = f.read()
    encrypted = cipher.encrypt(pad(data, AES.block_size))
    with open(encrypted_file, 'wb') as f:
        f.write(iv + encrypted)
    print(f"Encrypted file saved as {encrypted_file}")
    return encrypted_file

# Convert file to bitstream
def file_to_bitstream(input_file, bitstream_file):
    with open(input_file, "rb") as f:
        data = f.read()
    bitstream = ''.join(format(byte, '08b') for byte in data)
    with open(bitstream_file, "w") as f:
        f.write(bitstream)
    print(f"Bitstream saved to {bitstream_file}, length = {len(bitstream)} bits")

# Main process
if __name__ == "__main__":
    input_folder = "input"
    compressed_folder = "compressed"
    encrypted_folder = "encrypted"
    bitstream_folder = "bitstreams"

    ensure_folder(compressed_folder)
    ensure_folder(encrypted_folder)
    ensure_folder(bitstream_folder)

    # Input for file path
    file_name = input("Enter file name (with extension, from input/ folder): ")
    file_path = os.path.join(input_folder, file_name)
    base_name = os.path.splitext(file_name)[0]
    ext = os.path.splitext(file_name)[1].lower()

    key = "secret_key" # Key for encryption

    if ext in [".jpg", ".jpeg", ".png", ".bmp"]:
        compressed_path = os.path.join(compressed_folder, f"{base_name}_compressed.jpg")
        encrypted_file = os.path.join(encrypted_folder, f"{base_name}_compressed_encrypted.bin")
        bitstream_file = os.path.join(bitstream_folder, f"{base_name}_compressed_encrypted_bitstream.txt")

        compress_image(file_path, compressed_path, target_kb=5)
        encrypt_file(compressed_path, encrypted_file, key)
        file_to_bitstream(encrypted_file, bitstream_file)

    elif ext == ".txt":
        encrypted_file = os.path.join(encrypted_folder, f"{base_name}_encrypted.bin")
        bitstream_file = os.path.join(bitstream_folder, f"{base_name}_encrypted_bitstream.txt")

        encrypt_file(file_path, encrypted_file, key)
        file_to_bitstream(encrypted_file, bitstream_file)

    else:
        print("Unsupported file type. Only images and text files are allowed.")