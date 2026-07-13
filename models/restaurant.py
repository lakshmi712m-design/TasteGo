"""
Restaurant model for the restaurants table.
"""
TABLE_NAME = "restaurants"


def from_row(row):
    """Build a dict from a restaurants row (name = restaurant name, address, location, status)."""
    if row is None:
        return None
    return {
        "id": row.get("id"),
        "name": row.get("name"),
        "address": row.get("address"),
        "location": row.get("location"),
        "status": row.get("status"),
        "created_at": str(row.get("created_at")) if row.get("created_at") else None,
    }
