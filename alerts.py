from datetime import date


def due_status(due_date, today):
    days = (date.fromisoformat(due_date) - today).days
    if days < 0:
        return "overdue"
    return "due_soon" if days <= 5 else "upcoming"


def limit_status(start_reading, current_reading, days_passed, limit):
    used = current_reading - start_reading
    projected = round(used / days_passed * 60)
    if used >= limit:
        status = "exceeded"
    elif used >= 0.8 * limit or projected > limit:
        status = "warning"
    else:
        status = "safe"
    return {"used": used, "projected": projected, "limit": limit, "status": status}
