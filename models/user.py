"""
User model for the users table.
Maps to the users table defined in database/db_schema.sql.
"""
TABLE_NAME = "users"

ROLES = ("admin", "restaurant_staff", "delivery_partner", "customer")

# Roles that can self-register (admin can only be created via seed/back-office).
REGISTRATION_ROLES = ("restaurant_staff", "delivery_partner", "customer")


def from_row(row, include_created_at=True):
    """Build a dict from a users row (id, name, email, role, created_at; exclude password)."""
    if row is None:
        return None
    out = {
        "id": row.get("id"),
        "name": row.get("name"),
        "email": row.get("email"),
        "role": row.get("role"),
    }
    if include_created_at:
        out["created_at"] = str(row.get("created_at")) if row.get("created_at") else None
    return out
