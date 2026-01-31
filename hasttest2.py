from PIL import Image

def dhash(path, hash_size=8):
    with Image.open(path) as img:
        bits = horizontal_diff_bits(img, hash_size=hash_size)
    return bits_to_int(bits)


def horizontal_diff_bits(img: Image.Image, hash_size: int = 8) -> list[int]:
    """
    Step 3 of dHash:
    - Take an image
    - Convert to grayscale
    - Resize to (hash_size + 1, hash_size)
    - For each row, compare each pixel to the pixel to its right
    - Return a list of bits (0/1), length = hash_size * hash_size
    """

    # 1) Ensure grayscale ("L" = 8-bit pixels, black and white)
    gray = img.convert("L")

    # 2) Resize so each row has (hash_size + 1) pixels
    #    That gives us hash_size horizontal comparisons per row.
    small = gray.resize((hash_size + 1, hash_size), Image.BILINEAR)

    # 3) Grab pixels as a flat list in row-major order (top row first)
    pixels = list(small.getdata())

    bits = []

    width = hash_size + 1  # number of pixels per row in the resized image

    # 4) Walk row by row
    for row in range(hash_size):
        row_start = row * width  # index in the flat list where this row begins

        # 5) Compare each pixel to the one immediately to the right
        for col in range(hash_size):
            left  = pixels[row_start + col]
            right = pixels[row_start + col + 1]

            # The core question:
            # "Is the left pixel brighter than the right pixel?"
            bits.append(1 if left > right else 0)

    return bits

def bits_to_int(bits):
    value = 0
    for b in bits:
        value = (value << 1) | b
    return value

def hamming_distance(h1, h2):
    # XOR highlights bits that differ (1 where different)
    x = h1 ^ h2
    # count the 1s
    return bin(x).count("1")

if __name__ == "__main__":
    h1 = dhash("testA_1.jpg")
    h2 = dhash("testA_2.jpg")

    d = hamming_distance(h1, h2)
    print("DISTANCE:", d)
    print("hash a:", f"{h1:064b}")
    print("hash b:", f"{h2:064b}")

"""
0–4: basically the same frame

5–8: very similar (burst neighbors)

9–14: maybe related

>14: different
"""

