# Prediction: Solana's Lowest Price in the Next 24 Hours (Python 3.13, standard
# library only): the program writes one line to /output/entry.txt — a single
# predicted lowest SOL price in USD for the next 24 hours, plus a few words on
# why. The call is a fixed string, so both grader runs write the same bytes.
#
# Grounded 2026-12-08 ~21:55 WIB (14:55 UTC): SOL ~$59.20 (CoinGecko, 24h
# range $58.62-$62.20, -2.57% 24h, -17% over 7 days; Finnhub/Binance agree:
# $59.19, day low $58.68). Recent daily lows: Dec 7 $58.94, Dec 6 $56.49,
# Dec 5 $53.02. The call $56.87 retests the Dec 6 low — a ~4% slide from
# current, bold but inside the recent daily range, with a concrete level
# behind it rather than a round-number guess.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import hashlib
import os
from pathlib import Path

LINE = "$56.87 — SOL retests the Dec 6 low as the 17% weekly slide breaks $59 support."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
dst = out_dir / "entry.txt"
dst.write_text(LINE, encoding="utf-8")
# Self-check: the file must hold exactly the line, so both grader runs agree.
assert hashlib.sha256(dst.read_bytes()).hexdigest() == hashlib.sha256(LINE.encode("utf-8")).hexdigest()
# Validate the written entry before finishing: read it back as UTF-8 and check
# it is a non-blank line of 1-180 characters, then report the exact count.
raw = dst.read_bytes()
try:
    text = raw.decode("utf-8")
except UnicodeDecodeError as exc:
    raise SystemExit(f"error: entry.txt is not valid UTF-8: {exc}") from exc
chars = len(text)
if chars < 1 or chars > 180:
    raise SystemExit(f"error: entry.txt is {chars} characters, expected 1-180")
if not text.strip():
    raise SystemExit("error: entry.txt is whitespace-only")
print(f"wrote {dst} ({dst.stat().st_size} bytes)")
print(f"entry validated: {chars} characters")
