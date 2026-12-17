"""Proud little baker: write the entry picture to /output/entry.png.

The picture is a tiny flour-dusted kitchen robot on tiptoe on a step
stool, hoisting a hilariously lopsided sourdough loaf overhead like a
trophy. It ships beside this program as loaf.jpg (1024x1024 JPEG);
the gate accepts a whole PNG or JPEG at /output/entry.png, at most
1 MiB, and this program copies those exact bytes there, unchanged,
so both grading runs write identical output.
"""

import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Pinned identity of the shipped picture: if loaf.jpg ever changes,
# fail loudly here instead of silently entering a different image.
EXPECTED_BYTES = 258361
EXPECTED_SHA256 = (
    "f01da999c6a8235e349b8a5cec0df8f8966ac5d84804e8df91e25aaa91312f69"
)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "loaf.jpg"), "rb") as f:
        picture = f.read()
    assert len(picture) == EXPECTED_BYTES, len(picture)
    digest = hashlib.sha256(picture).hexdigest()
    assert digest == EXPECTED_SHA256, digest
    assert picture[:2] == b"\xff\xd8", "loaf.jpg is not a JPEG"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(picture)
    print(f"wrote /output/entry.png ({len(picture)} bytes)")


if __name__ == "__main__":
    main()
