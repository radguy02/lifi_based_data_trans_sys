from PIL import Image
import os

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

def image_to_binary_file(image_path, binary_file):
    with open(image_path, "rb") as f:
        data = f.read()
    binary_stream = ''.join(format(byte, '08b') for byte in data)

    with open(binary_file, "w") as f:
        f.write(binary_stream)

    print(f"Binary stream saved to {binary_file}, length={len(binary_stream)} bits")


img_path = input("Image file name (with extension): ")
compressed_path = img_path.split('.')[0] + "_compressed.jpg"
binary_file = img_path.split('.')[0]+ "_binary_stream.txt"

compress_image(img_path, compressed_path, target_kb=5)
image_to_binary_file(compressed_path, binary_file)