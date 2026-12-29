"""Cat who definitely didn't touch the sofa — make.fun image entry.

The picture (cat.jpg, generated for this entry) shows an orange tabby
sitting beside a shredded sofa, one paw raised as if swearing an oath,
with a trail of fur paw-prints leading from the sofa to the cat.
This program copies that image to /output/entry.png, the path the
grader reads. The scorer accepts a whole PNG or JPEG there.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.jpg")
    if not os.path.exists(source):  # grader may run from the repo root
        source = os.path.join(os.getcwd(), "cat.jpg")
    with open(source, "rb") as f:
        magic = f.read(3)
    assert magic[:2] == b"\xff\xd8", "cat.jpg must be a JPEG"
    assert os.path.getsize(source) <= 1_048_576, "image over 1 MiB cap"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
