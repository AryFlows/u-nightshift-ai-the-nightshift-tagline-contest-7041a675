import os
from pathlib import Path

TAGLINE = "Nightshift counts every real x402 agent payment on-chain, then corrects itself in public."


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def main() -> None:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = (TAGLINE + "\n").encode("utf-8")
    (out_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
