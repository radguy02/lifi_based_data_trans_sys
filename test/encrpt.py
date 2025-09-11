from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad

def encrypt_file(input_file, encrypted_file, key):
    key = key.ljust(32, '0')[:32].encode()
    # Random IV (16 bytes)
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)

    # Read image in bytes
    with open(input_file, 'rb') as f:
        data = f.read()

    # Padding
    encrypted = cipher.encrypt(pad(data, AES.block_size))

    # Save IV + ciphertext
    with open(encrypted_file, 'wb') as f:
        f.write(iv + encrypted)

    print(f"Encrypted file saved as {encrypted_file}")

input_img = "test_img_compressed.jpg"     # compressed image
encrypted_file = "encrypted.bin"   # output file
key = "my_secret_key" 

encrypt_file(input_img, encrypted_file, key)
