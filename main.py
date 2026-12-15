"""Write the same-face image formula to the output directory."""

import os
from pathlib import Path


def main() -> None:
    formula_path = Path(__file__).resolve().parent / "entry.txt"
    payload = formula_path.read_bytes()
    for marker in (b"FACE LOCK", b"TEMPLATE", b"CHECKLIST"):
        if marker not in payload:
            raise SystemExit(f"formula is missing {marker.decode()}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    # /output is a mount: clear its files, never remove the directory.
    for child in out.iterdir():
        if child.is_file() and not child.name.startswith("."):
            child.unlink()
    (out / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
