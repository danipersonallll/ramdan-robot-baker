#!/usr/bin/env python3
"""Robot Baker: delivers the bundled bread picture."""
import os
import shutil


def serve_loaf() -> None:
    # One square picture: flour, pride, and a loaf held high.
    bakery = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(bakery, exist_ok=True)
    counter = os.path.dirname(os.path.abspath(__file__))
    loaf_shot = os.path.join(counter, "picture.jpg")
    plate = os.path.join(bakery, "entry.png")
    shutil.copyfile(loaf_shot, plate)


if __name__ == "__main__":
    serve_loaf()
