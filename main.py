"""The Cat Clearly Did Not Knock Over That Mug.

Bounty: https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22
Writes the square picture to the output directory.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "picture.jpg")
    out_dir = os.environ.get("OUTPUT_DIR", os.path.join(here, "output"))
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(dst)


if __name__ == "__main__":
    main()
