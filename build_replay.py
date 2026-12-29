"""Rebuild play.lua from the published input data using Python 3.8+."""
from pathlib import Path
import argparse
import hashlib

ROOT = Path(__file__).resolve().parent
SHA256 = "e55408e36f4b10d68cd3015b60d75ffa15263e7d35d4329d175589dd25d660cb"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, default=ROOT / "round129.bin")
    parser.add_argument("--r08", action="store_true", help="also create round129.r08")
    args = parser.parse_args()
    data = args.source.read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256:
        parser.error("Expected the unmodified Round 129 stream. Check the download.")
    dest = ROOT / "round129.r08"
    if args.r08 and dest.exists() and dest.read_bytes() != data:
        parser.error("Refusing to replace a different round129.r08")
    template = (ROOT / "reader.lua.in").read_text(encoding="ascii")
    if template.count("@DATA@") != 1:
        parser.error("Invalid reader template")
    rows = ('"' + data[i:i+2048].hex() + '",' for i in range(0, len(data), 2048))
    script = template.replace("@DATA@", "\n".join(rows)).encode("ascii")
    (ROOT / "play.lua").write_bytes(script)
    print("play.lua SHA-256", hashlib.sha256(script).hexdigest())
    if args.r08 and not dest.exists():
        dest.write_bytes(data)
        print("Created", dest)


if __name__ == "__main__":
    main()
