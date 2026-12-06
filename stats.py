def summary(bills):  # latest bill first
    known = [b for b in bills if b["units"]]
    if not known:
        return {"message_code": "need_units"}
    last = known[0]
    recent = known[:3]
    units = sum(b["units"] for b in recent) / len(recent)
    rate = sum(b["amount"] for b in recent) / sum(b["units"] for b in recent)
    out = {
        "last_units": last["units"],
        "approx_daily_units": round(last["units"] / 60, 1),
        "approx_monthly_units": round(last["units"] / 2),
        "next_units_estimate": round(units),
        "next_amount_rough": round(units * rate),
        "based_on_bills": len(recent),
    }
    if len(known) > 1:
        prev = known[1]["units"]
        out["change_percent"] = round((last["units"] - prev) / prev * 100, 1)
    return out
