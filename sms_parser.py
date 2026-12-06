import re
from datetime import datetime

AMT = r"Rs\.?\s*(?P<amount>[\d,]+(?:\.\d+)?)"
SC = r"SC\.?\s*No\.?\s*:?\s*(?P<sc_no>\d+)"
DATE = r"(?P<date>\d{2}/\d{2}/\d{4})"

PATTERNS = {
    "due": (
        rf"Electricity charges(?:\s+of)?\s+{AMT}\s+for\s+"
        rf"(?:(?P<units>\d+)\s+units\s+for\s+)?"  # units optional
        rf"{SC}\s+is due on\s+{DATE}"
    ),
    "paid": rf"Payment received for\s+{AMT}\s+on\s+{DATE}\s+for\s+{SC}",
}


def parse_sms(text):
    results = []
    for kind, pattern in PATTERNS.items():
        for m in re.finditer(pattern, text, re.IGNORECASE):
            units = m.groupdict().get("units")
            results.append({
                "type": kind,
                "sc_no": m["sc_no"],  # string: leading zero pogakoodadhu
                "amount": float(m["amount"].replace(",", "")),
                "units": int(units) if units else None,
                "date": datetime.strptime(m["date"], "%d/%m/%Y").date().isoformat(),
            })
    return results
