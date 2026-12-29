import os
import sys
from pathlib import Path

TEXT = "D1 stamp: We have one kettle. Jo: make a four-minute timer with one start button; she sent a working page. D2 stamp: Ari: change the alarm to one click; he sent a page with no sound. D3 stamp: Ari sent the click after we asked again. The kettle is still manual."

def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))

def main():
    assert 1 <= len(TEXT) <= 280
    directory = Path(output_dir())
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)

if __name__ == "__main__":
    main()
