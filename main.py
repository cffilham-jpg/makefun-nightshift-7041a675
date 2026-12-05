"""Write and validate one reproducible Nightshift tagline.
The line names the measured economy and makes corrections part of its promise.
"""

import hashlib
import os
import tempfile
from pathlib import Path

TEXT = "Nightshift measures the real x402 agent-payments economy on-chain, corrections included."
CHAR_LIMIT = 100


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    for candidate in (Path("/output"), Path("out")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return Path(tempfile.mkdtemp(prefix="makefun-nightshift-7041a675-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != TEXT:
        raise ValueError("Content check failed: entry.txt differs from the chosen tagline")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("Length check failed: the tagline must contain 1 to 100 characters")
    if len(text.split()) >= 15:
        raise ValueError("Word count check failed: the tagline must have fewer than fifteen words")
    if text.endswith("\n"):
        raise ValueError("Newline check failed: entry.txt ends with a newline")
    if text != text.strip():
        raise ValueError("Whitespace check failed: the tagline has leading or trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(TEXT.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
