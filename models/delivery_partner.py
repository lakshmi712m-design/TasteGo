"""
Delivery partner model for the delivery_partners table.
Links to users via user_id for login; delivery_area is the assigned area.
"""
TABLE_NAME = "delivery_partners"


def from_row(row, include_email=False):
    """Build a dict from a delivery_partners row (optionally with email from joined users)."""
    if row is None:
        return None
    out = {
        "id": row.get("id"),
        "name": row.get("name"),
        "user_id": row.get("user_id"),
        "delivery_area": row.get("delivery_area"),
        "status": row.get("status"),
        "created_at": str(row.get("created_at")) if row.get("created_at") else None,
    }
    if include_email and "email" in row:
        out["email"] = row.get("email")
    return out
