"""
Menu item model for the menu_items table.
"""
TABLE_NAME = "menu_items"


def from_row(row):
    """Build a dict from a menu_items row."""
    if row is None:
        return None
    return {
        "id": row.get("id"),
        "restaurant_id": row.get("restaurant_id"),
        "name": row.get("name"),
        "price": float(row.get("price")) if row.get("price") is not None else None,
        "is_available": bool(row.get("is_available")),
        "created_at": str(row.get("created_at")) if row.get("created_at") else None,
    }
