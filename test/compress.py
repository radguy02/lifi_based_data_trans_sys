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

# use this when taking input
# img_path = input("Image file name (with extension): ")

#test img
img_path = "test_image.jpg"

compressed_path = img_path.split('.')[0] + "_compressed.jpg"

compress_image(img_path, compressed_path, target_kb=5)