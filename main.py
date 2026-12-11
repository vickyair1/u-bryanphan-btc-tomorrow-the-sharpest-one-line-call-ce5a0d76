# Dec 12 expiry-unwind call: assemble the one-line entry from priced parts.
import os

SPOT_ANCHOR = 47178          # BTC print anchoring the percentage move
UPLIFT = 1.065               # Saturday squeeze factor over the anchor
EXPIRY_NOTIONAL = "$1.74B"   # Deribit weekly open interest expiring Friday
HEDGE_FLOW = "$105M"         # put-hedge notional concentrated at one strike
HEDGE_STRIKE = 50000
MAX_PAIN = 54000
EXPIRY_CLOCK = "08:00 UTC"
CLOSE_DAY = "Dec 12"


def money(value):
    return "$" + format(value, ",")


def compose_call():
    close_price = round(SPOT_ANCHOR * UPLIFT)
    pct = round((UPLIFT - 1) * 100, 1)
    opening = f"BTC closes {CLOSE_DAY} at {money(close_price)}, up {pct}% from {money(SPOT_ANCHOR)}"
    catalyst = (
        f"Fri's {EXPIRY_CLOCK} {EXPIRY_NOTIONAL} Deribit expiry "
        f"lifts {HEDGE_FLOW} in {money(HEDGE_STRIKE)} put hedges "
        f"toward {money(MAX_PAIN)} max pain"
    )
    return opening + ": " + catalyst + "."


def emit_entry():
    sentence = compose_call()
    assert 1 <= len(sentence) <= 160
    target_dir = "/output"
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")


emit_entry()
