"""
Test table model for database connectivity verification.
Maps to the connection_test table defined in database/db_schema.sql.
"""
# Table name for raw SQL use
TABLE_NAME = "connection_test"


def from_row(row):
    """Build a simple dict from a connection_test row (id, name, created_at)."""
    if row is None:
        return None
    return {
        "id": row.get("id"),
        "name": row.get("name"),
        "created_at": str(row.get("created_at")) if row.get("created_at") else None,
    }
