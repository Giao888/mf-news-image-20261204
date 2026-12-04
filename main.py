"""Entry for make.fun's "Sum up 4 December's world news in one image":
a front-page image of 4 Dec 2026 world news. The image itself ships as
image.png beside this file; running this script copies it to entry.png
in the output directory after checking it is a real PNG."""

import os

IMAGE_NAME = "image.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def load_image():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, IMAGE_NAME)
    with open(path, "rb") as f:
        data = f.read()
    if not data.startswith(PNG_MAGIC):
        raise ValueError("image.png is not a PNG file")
    if len(data) < 1000:
        raise ValueError("image.png looks truncated")
    # PNG IHDR: width and height are the first 8 bytes after the
    # 8-byte signature + 8-byte chunk header.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"unexpected front-page size {width}x{height}")
    return data, (width, height)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    data, (width, height) = load_image()
    target = os.path.join(out, "entry.png")
    with open(target, "wb") as f:
        f.write(data)
    print(f"wrote entry.png ({len(data)} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
