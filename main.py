"""Write the single entry image to /output/entry.png.

The picture: an orange tabby sits primly beside a teal sofa, paws tucked,
eyes wide with complete innocence, while its own long tail arcs behind its
back and the tail tip is still hooked into the cushion seam, pulling out a
plume of stuffing on one taut unraveling thread. The cushion holds the
claw marks, the fur, the toppled cushion and a half-buried TV remote.
The face says never. The tail is still doing it.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "image.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")
    with open(source, "rb") as src:
        data = src.read()
    with open(target, "wb") as dst:
        dst.write(data)
    print("wrote", target, len(data), "bytes")


if __name__ == "__main__":
    main()
