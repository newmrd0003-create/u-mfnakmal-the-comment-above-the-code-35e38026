"""The Comment Above the Code — make.fun entry generator.

Deterministic program: writes the entry to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) only.
No network, no randomness, no writes anywhere else.
"""

import hashlib
import os

ENTRY = "// TODO: delete before launch. Launch was 2014. This TODO now qualifies for a pension and outranks me."


def validate(text: str) -> None:
    """Gate: 1-200 chars, UTF-8 encodable, single line, not whitespace-only."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Write-verify: read back and confirm identical bytes + sha256.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise RuntimeError("write-verify failed: entry.txt content mismatch")
    print(f"wrote {path} ({len(ENTRY)} chars)")
    print(f"sha256: {hashlib.sha256(written).hexdigest()}")


if __name__ == "__main__":
    main()
