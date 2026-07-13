"""
Session cart for customers. Cart holds items from one restaurant at a time.
Structure: { "restaurant_id": int, "restaurant_name": str, "items": [ {"menu_item_id": int, "item_name": str, "price": float, "quantity": int} ] }
"""
from flask import session


def get_cart():
    """Return current cart dict or empty cart structure."""
    cart = session.get("cart")
    if not cart or not isinstance(cart.get("items"), list):
        return {"restaurant_id": None, "restaurant_name": "", "items": []}
    return cart


def set_cart(cart):
    """Persist cart to session. Call session.modified = True if mutating in place."""
    session["cart"] = cart
    session.modified = True


def cart_restaurant_id():
    """Return restaurant_id of cart or None if empty."""
    return get_cart().get("restaurant_id")


def add_to_cart(restaurant_id, restaurant_name, menu_item_id, item_name, price, quantity=1):
    """
    Add item to cart. If cart has items from another restaurant, replace cart.
    If item already in cart, increase quantity. Returns updated cart.
    """
    cart = get_cart()
    if cart["restaurant_id"] is not None and cart["restaurant_id"] != restaurant_id:
        cart = {"restaurant_id": restaurant_id, "restaurant_name": restaurant_name, "items": []}
    elif not cart["items"]:
        cart = {"restaurant_id": restaurant_id, "restaurant_name": restaurant_name, "items": []}

    price = float(price)
    found = False
    for entry in cart["items"]:
        if entry.get("menu_item_id") == menu_item_id:
            entry["quantity"] = entry["quantity"] + quantity
            found = True
            break
    if not found:
        cart["items"].append({
            "menu_item_id": menu_item_id,
            "item_name": item_name,
            "price": price,
            "quantity": quantity,
        })
    set_cart(cart)
    return cart


def update_cart_item_quantity(menu_item_id, quantity):
    """Set quantity for menu_item_id. If quantity <= 0, remove item. Returns updated cart."""
    cart = get_cart()
    if not cart["items"]:
        return cart
    new_items = []
    for entry in cart["items"]:
        if entry.get("menu_item_id") == menu_item_id:
            if quantity > 0:
                entry["quantity"] = quantity
                new_items.append(entry)
        else:
            new_items.append(entry)
    cart["items"] = new_items
    if not new_items:
        cart["restaurant_id"] = None
        cart["restaurant_name"] = ""
    set_cart(cart)
    return cart


def remove_from_cart(menu_item_id):
    """Remove one item by menu_item_id. Returns updated cart."""
    return update_cart_item_quantity(menu_item_id, 0)


def clear_cart():
    """Empty the cart."""
    set_cart({"restaurant_id": None, "restaurant_name": "", "items": []})


def cart_total():
    """Return total price of cart (sum of item price * quantity)."""
    cart = get_cart()
    total = 0.0
    for entry in cart.get("items") or []:
        total += float(entry.get("price", 0)) * int(entry.get("quantity", 0))
    return round(total, 2)
