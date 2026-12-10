"""Astral Age Sprint entry.

Copies the sheet of 8 stills from this entry's video (keyframes.jpg) to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png) and prints its path.
Gate: JPEG or PNG of at most 1024 by 1024 pixels and 1,048,576 bytes.

The video itself (video.mp4, vertical 1080x1920, H.264 + AAC, 60 seconds)
and the program that made it (make_video.py) are in this repository.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(here, "keyframes.jpg"), out)
    print(out)


if __name__ == "__main__":
    main()
