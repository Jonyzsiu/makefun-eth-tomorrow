"""ETH tomorrow forecast: one sharp price call, written to /output/entry.txt."""

import os

TARGET = 1463
INVALIDATION = 1324
TODAY_PRICE = 1390
TRIGGER_HIGH = 1424

ENTRY = (
    "Call: ETH closes tomorrow at $1,463, up from about $1,390 today.\n"
    "Why: the Dec 4 flush to $1,300 liquidated roughly $600M of leveraged longs "
    "and cleared the weak hands; ETH has since reclaimed the $1,312 pivot and "
    "held $1,330-$1,350 on $32B of volume, while ETF selling is slowing after "
    "$70M of outflows. A break above today's $1,424 high forces crowded shorts "
    "below $1,400 to cover, and thin weekend liquidity carries price back toward "
    "the Dec 3 breakdown zone at $1,460-$1,480.\n"
    "Wrong if: an hourly close below $1,324 - that loses the pivot and reopens $1,245."
)


def main():
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= 600, f"entry length {len(text.strip())} out of gate"
    assert f"{TARGET:,}" in text and f"{INVALIDATION:,}" in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
