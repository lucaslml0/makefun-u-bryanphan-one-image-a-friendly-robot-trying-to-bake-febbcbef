#!/usr/bin/env python3
"""Post-process the generated candidate into entry.png (1024x1024, <= 1 MiB).

Generation route: Cloudflare Workers AI FLUX.1 schnell (free), prompt:
"Pixar 3D animated film still, square: tiny earnest round kitchen robot
covered in white flour dust, flour on its chef hat, face, arms and belly,
huge proud eyes looking at viewer, triumphantly holding overhead a
hilariously lopsided sourdough loaf shaped like a lopsided teardrop, left
half enormous puffy balloon dome, right half tiny shriveled sagging
drooping tail hanging down, clearly asymmetrical wonky bread, golden
scored crust with flour patches, warm cozy bakery blurred background,
soft golden cinematic light, robot and wonky loaf fill frame, one funny
clear comic idea, no text"
Six candidates were generated; cand5.jpg was picked for the clearest
lopsided loaf, visible flour on the robot, and the proudest expression.
The full-color PNG exceeded 1 MiB, so the 256-color quantized PNG ships;
visually indistinguishable at this size.
"""
import hashlib
import os
import sys

from PIL import Image

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidates", "cand5.jpg")
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1_048_576


def main() -> int:
    img = Image.open(SRC).convert("RGB")
    # Center-crop to square, then resize to exactly 1024x1024.
    w, h = img.size
    side = min(w, h)
    img = img.crop(((w - side) // 2, (h - side) // 2, (w + side) // 2, (h + side) // 2))
    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(DST, "PNG", optimize=True)
    if os.path.getsize(DST) > MAX_BYTES:
        # Quantize progressively until under the gate limit.
        for colors in (256, 192, 128, 96, 64):
            img.quantize(colors=colors, method=Image.MEDIANCUT).save(DST, "PNG", optimize=True)
            if os.path.getsize(DST) <= MAX_BYTES:
                break
    size = os.path.getsize(DST)
    check = Image.open(DST)
    digest = hashlib.sha256(open(DST, "rb").read()).hexdigest()
    print(f"entry.png {check.format} {check.size[0]}x{check.size[1]} {size} bytes sha256={digest}")
    assert check.size == (1024, 1024) and size <= MAX_BYTES
    return 0


if __name__ == "__main__":
    sys.exit(main())
