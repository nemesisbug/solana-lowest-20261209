"""Solana lowest-price prediction entry."""

from pathlib import Path

ENTRY = (
    "$57.84 - SOL failed to reclaim $60 while BTC stays soft, so one "
    "liquidation sweep under $58 shakes out late longs before buyers step in."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
