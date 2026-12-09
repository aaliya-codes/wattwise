"""Tamil Nadu domestic (home) tariff for one 2-month billing cycle.

Checked on 2026-12-08:
- Free units: G.O. (Ms) No. 50 of 10 May 2026 (200 free units up to 500 units per
  cycle, 100 above that), applied by TNERC Order No. 5 of 2026.
- Slab rates: the domestic rates consumers actually pay. The state government absorbs
  the 2025 and 2026 inflation revisions for domestic consumers.
- No fixed charge or duty is added for domestic bills.
- Verified against two real TANGEDCO bills: 627 units = Rs.3135, 727 units = Rs.4080.

Shops, offices and industry use different rates and are NOT covered here.
"""
from decimal import ROUND_HALF_UP, Decimal

CHECKED_ON = "2026-12-08"
THRESHOLD = 500
FREE_UP_TO_THRESHOLD = 200
FREE_ABOVE_THRESHOLD = 100
# (from units, up to units, rate per unit in rupees) on the cumulative unit count
BANDS = [
    (0, 400, "4.70"),
    (400, 500, "6.30"),
    (500, 600, "8.40"),
    (600, 800, "9.45"),
    (800, 1000, "10.50"),
    (1000, None, "11.55"),
]


def domestic_bill(units: int) -> dict:
    free = FREE_UP_TO_THRESHOLD if units <= THRESHOLD else FREE_ABOVE_THRESHOLD
    total = Decimal(0)
    lines = []
    for lo, hi, rate in BANDS:
        start = max(lo, free)
        end = units if hi is None else min(hi, units)
        n = end - start
        if n > 0:
            amount = Decimal(n) * Decimal(rate)
            total += amount
            lines.append({
                "from": start + 1, "to": end, "units": n,
                "rate": float(rate), "amount": float(amount),
            })
    rounded = int(total.quantize(Decimal(1), rounding=ROUND_HALF_UP))
    return {
        "units": units,
        "free_units": free,
        "free_used": min(units, free),
        "lines": lines,
        "total": rounded,
        "avg_per_unit": round(rounded / units, 2) if units else 0,
        "above_threshold": units > THRESHOLD,
        "checked_on": CHECKED_ON,
    }
