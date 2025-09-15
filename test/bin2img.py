def binary_file_to_image(binary_file, output_path):
    with open(binary_file, "r") as f:
        binary_stream = f.read()

    byte_array = bytearray(
        int(binary_stream[i:i+8], 2) for i in range(0, len(binary_stream), 8)
    )
    with open(output_path, "wb") as f:
        f.write(byte_array)

    print(f"Reconstructed image saved as {output_path}")

# User input for binary file path for testing
# binary_file = input("Enter the binary file [txt]: ")

binary_file = "binary_output.txt"
reconstructed_path = "reconstructed.jpg"

binary_file_to_image(binary_file, reconstructed_path)
