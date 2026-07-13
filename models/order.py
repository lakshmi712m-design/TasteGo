"""
Order and order_items helpers for restaurant dashboard and customer orders.
"""
# Order status flow: Placed -> Preparing -> Out for Delivery -> Delivered. Cancelled is final.
ORDER_STATUS_PLACED = "Placed"
ORDER_STATUS_PREPARING = "Preparing"
ORDER_STATUS_OUT_FOR_DELIVERY = "Out for Delivery"
ORDER_STATUS_DELIVERED = "Delivered"
ORDER_STATUS_CANCELLED = "Cancelled"

ORDER_STATUSES = (
    ORDER_STATUS_PLACED,
    ORDER_STATUS_PREPARING,
    ORDER_STATUS_OUT_FOR_DELIVERY,
    ORDER_STATUS_DELIVERED,
    ORDER_STATUS_CANCELLED,
)
FINAL_ORDER_STATUSES = (ORDER_STATUS_DELIVERED, ORDER_STATUS_CANCELLED)
EDITABLE_ORDER_STATUS = ORDER_STATUS_PLACED
ACTIVE_ORDER_STATUSES = (ORDER_STATUS_PLACED, ORDER_STATUS_PREPARING, ORDER_STATUS_OUT_FOR_DELIVERY)

# Next status allowed for restaurant staff.
RESTAURANT_NEXT_STATUS = {
    ORDER_STATUS_PLACED: ORDER_STATUS_PREPARING,
    ORDER_STATUS_PREPARING: ORDER_STATUS_OUT_FOR_DELIVERY,
    ORDER_STATUS_OUT_FOR_DELIVERY: ORDER_STATUS_DELIVERED,
}


def order_from_row(row):
    """Build a dict from an orders row (optional: customer_name, delivery_partner_name from joins)."""
    if row is None:
        return None
    out = {
        "id": row.get("id"),
        "customer_id": row.get("customer_id"),
        "restaurant_id": row.get("restaurant_id"),
        "delivery_partner_id": row.get("delivery_partner_id"),
        "status": row.get("status"),
        "created_at": str(row.get("created_at")) if row.get("created_at") else None,
    }
    if "customer_name" in row:
        out["customer_name"] = row.get("customer_name")
    if "delivery_partner_name" in row:
        out["delivery_partner_name"] = row.get("delivery_partner_name")
    return out


def order_item_from_row(row):
    """Build a dict from an order_items row (includes menu_item_id for edit)."""
    if row is None:
        return None
    out = {
        "id": row.get("id"),
        "order_id": row.get("order_id"),
        "item_name": row.get("item_name"),
        "quantity": row.get("quantity"),
        "price": float(row.get("price")) if row.get("price") is not None else None,
    }
    if "menu_item_id" in row:
        out["menu_item_id"] = row.get("menu_item_id")
    return out
