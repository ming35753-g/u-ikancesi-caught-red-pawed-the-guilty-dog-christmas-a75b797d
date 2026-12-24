"""Write the guilty-dog Christmas picture to /output/entry.png.

The picture ships beside this file as entry.jpg (1024x1024 JPEG, well
under the 1 MiB gate). The gate accepts a whole PNG or JPEG at
/output/entry.png, so the program copies those bytes verbatim --
no re-encoding, no network, no dependencies beyond the standard
library.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.isfile(source):
        print(f"missing shipped picture: {source}", file=sys.stderr)
        return 1
    # Fail loudly rather than ship a picture the gate would refuse:
    # whole JPEG (SOI/EOI markers) and at most 1 MiB.
    with open(source, "rb") as handle:
        data = handle.read()
    if len(data) > 1_048_576:
        print(f"picture over 1 MiB gate: {len(data)} bytes", file=sys.stderr)
        return 1
    if not (data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9")):
        print("shipped picture is not a whole JPEG", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    size = os.path.getsize("/output/entry.png")
    print(f"wrote /output/entry.png ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
