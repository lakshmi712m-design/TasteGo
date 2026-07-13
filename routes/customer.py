"""
Customer dashboard: view active restaurants, restaurant menus, profile, cart, orders.
All routes require role = customer.
"""
import pymysql

from flask import Blueprint, current_app, flash, redirect, render_template, request, session, url_for

from config import get_connection
from models.menu_item import from_row as menu_item_from_row
from models.order import (
    ACTIVE_ORDER_STATUSES,
    EDITABLE_ORDER_STATUS,
    ORDER_STATUS_CANCELLED,
    ORDER_STATUS_PLACED,
    order_from_row,
    order_item_from_row,
)
from models.restaurant import from_row as restaurant_from_row
from utils.cart import (
    add_to_cart,
    cart_restaurant_id,
    cart_total,
    clear_cart,
    get_cart,
    remove_from_cart,
    update_cart_item_quantity,
)
from utils.role_checks import require_role

customer_bp = Blueprint("customer", __name__, url_prefix="/customer")


def _customer_guard():
    """Return redirect if not customer."""
    return require_role("customer")


def _get_restaurant_by_id(conn, restaurant_id, active_only=False):
    """Return restaurant row by id or None. If active_only, only return when status = active."""
    with conn.cursor() as cursor:
        if active_only:
            cursor.execute(
                "SELECT id, name, address, location, status, created_at FROM restaurants WHERE id = %s AND status = 'active'",
                (restaurant_id,),
            )
        else:
            cursor.execute(
                "SELECT id, name, address, location, status, created_at FROM restaurants WHERE id = %s",
                (restaurant_id,),
            )
        return cursor.fetchone()


@customer_bp.route("/dashboard")
def dashboard():
    """Customer home: list active restaurants and recent/active orders block."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    customer_id = session.get("user_id")
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, address, location, status, created_at FROM restaurants WHERE status = 'active' ORDER BY name",
                (),
            )
            rows = cursor.fetchall()
        restaurants = [restaurant_from_row(r) for r in rows]
        active_orders = []
        if customer_id:
            ph = ",".join(["%s"] * len(ACTIVE_ORDER_STATUSES))
            with conn.cursor() as cursor:
                cursor.execute(
                    """SELECT o.id, o.customer_id, o.restaurant_id, o.status, o.created_at, r.name AS restaurant_name
                       FROM orders o
                       LEFT JOIN restaurants r ON o.restaurant_id = r.id
                       WHERE o.customer_id = %s AND (o.status IN ("""
                    + ph
                    + """) OR o.status = 'pending')
                       ORDER BY o.created_at DESC LIMIT 10""",
                    (customer_id,) + ACTIVE_ORDER_STATUSES,
                )
                active_orders = [order_from_row(r) for r in cursor.fetchall()]
            for o in active_orders:
                if o.get("status") == "pending":
                    o["status"] = ORDER_STATUS_PLACED
        conn.close()
    except pymysql.Error:
        restaurants = []
        active_orders = []
    return render_template(
        "customer/dashboard.html",
        restaurants=restaurants,
        active_orders=active_orders,
        title="Restaurants",
    )


@customer_bp.route("/restaurants/<int:restaurant_id>/menu")
def restaurant_menu(restaurant_id):
    """View menu items of a selected (active) restaurant. Customer only."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    try:
        conn = get_connection(current_app.config)
        row = _get_restaurant_by_id(conn, restaurant_id, active_only=True)
        if not row:
            conn.close()
            return redirect(url_for("customer.dashboard"))
        restaurant = restaurant_from_row(row)
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, restaurant_id, name, price, is_available, created_at FROM menu_items WHERE restaurant_id = %s ORDER BY name",
                (restaurant_id,),
            )
            menu_rows = cursor.fetchall()
        conn.close()
        menu_items = [menu_item_from_row(r) for r in menu_rows]
    except pymysql.Error:
        restaurant = None
        menu_items = []
    if not restaurant:
        return redirect(url_for("customer.dashboard"))
    return render_template(
        "customer/restaurant_menu.html",
        restaurant=restaurant,
        menu_items=menu_items,
        title=restaurant["name"] + " – Menu",
    )


# --- Cart and ordering ---


@customer_bp.route("/cart/add", methods=["POST"])
def cart_add():
    """Add menu item to cart. Customer only. Redirect back to restaurant menu or dashboard."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    menu_item_id = request.form.get("menu_item_id", type=int)
    quantity = request.form.get("quantity", type=int, default=1)
    restaurant_id = request.form.get("restaurant_id", type=int)
    if not menu_item_id or not restaurant_id or quantity < 1:
        flash("Invalid request.", "error")
        if restaurant_id:
            return redirect(url_for("customer.restaurant_menu", restaurant_id=restaurant_id))
        return redirect(url_for("customer.dashboard"))
    try:
        conn = get_connection(current_app.config)
        row = _get_restaurant_by_id(conn, restaurant_id, active_only=True)
        if not row:
            conn.close()
            flash("Restaurant not found or inactive.", "error")
            return redirect(url_for("customer.restaurant_menu", restaurant_id=restaurant_id))
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, restaurant_id, name, price, is_available FROM menu_items WHERE id = %s AND restaurant_id = %s",
                (menu_item_id, restaurant_id),
            )
            item_row = cursor.fetchone()
        conn.close()
        if not item_row or not item_row.get("is_available"):
            flash("Item not found or not available.", "error")
            return redirect(url_for("customer.restaurant_menu", restaurant_id=restaurant_id))
        add_to_cart(
            restaurant_id,
            row.get("name", ""),
            menu_item_id,
            item_row.get("name", ""),
            item_row.get("price"),
            quantity,
        )
        flash("Item added to cart.", "success")
    except pymysql.Error:
        flash("Could not add item. Try again.", "error")
    return redirect(url_for("customer.restaurant_menu", restaurant_id=restaurant_id))


@customer_bp.route("/cart")
def cart_view():
    """Show cart. Customer only."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    cart = get_cart()
    total = cart_total()
    return render_template(
        "customer/cart.html",
        cart=cart,
        total=total,
        title="Your Cart",
    )


@customer_bp.route("/cart/update", methods=["POST"])
def cart_update():
    """Update quantity for a cart item. Quantity 0 removes. Customer only."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    menu_item_id = request.form.get("menu_item_id", type=int)
    quantity = request.form.get("quantity", type=int, default=0)
    if not menu_item_id:
        flash("Invalid request.", "error")
        return redirect(url_for("customer.cart_view"))
    update_cart_item_quantity(menu_item_id, quantity)
    if quantity <= 0:
        flash("Item removed from cart.", "success")
    else:
        flash("Cart updated.", "success")
    return redirect(url_for("customer.cart_view"))


@customer_bp.route("/cart/remove", methods=["POST"])
def cart_remove():
    """Remove item from cart. Customer only."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    menu_item_id = request.form.get("menu_item_id", type=int)
    if menu_item_id:
        remove_from_cart(menu_item_id)
        flash("Item removed from cart.", "success")
    return redirect(url_for("customer.cart_view"))


@customer_bp.route("/cart/place-order", methods=["POST"])
def place_order():
    """Create order from cart, clear cart. Customer only."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    customer_id = session.get("user_id")
    if not customer_id:
        return redirect(url_for("auth.login"))
    cart = get_cart()
    if not cart.get("items"):
        flash("Your cart is empty.", "error")
        return redirect(url_for("customer.cart_view"))
    restaurant_id = cart.get("restaurant_id")
    if not restaurant_id:
        flash("Cart error. Please try again.", "error")
        return redirect(url_for("customer.cart_view"))
    conn = None
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO orders (customer_id, restaurant_id, status) VALUES (%s, %s, %s)",
                (customer_id, restaurant_id, ORDER_STATUS_PLACED),
            )
            order_id = cursor.lastrowid
            for entry in cart["items"]:
                cursor.execute(
                    "INSERT INTO order_items (order_id, menu_item_id, item_name, quantity, price) VALUES (%s, %s, %s, %s, %s)",
                    (
                        order_id,
                        entry["menu_item_id"],
                        entry["item_name"],
                        entry["quantity"],
                        entry["price"],
                    ),
                )
            conn.commit()
        clear_cart()
        flash("Order placed successfully.", "success")
        return redirect(url_for("customer.order_detail", order_id=order_id))
    except pymysql.Error:
        if conn:
            conn.rollback()
            conn.close()
        flash("Failed to place order. Please try again.", "error")
        return redirect(url_for("customer.cart_view"))


def _get_order_for_customer(conn, order_id, customer_id):
    """Return order row if it belongs to customer, else None. Includes delivery_partner_id."""
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT id, customer_id, restaurant_id, delivery_partner_id, status, created_at FROM orders WHERE id = %s AND customer_id = %s",
            (order_id, customer_id),
        )
        return cursor.fetchone()


@customer_bp.route("/orders")
def orders_list():
    """List customer's orders with optional filter: all, active, delivered, cancelled. Customer only."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    customer_id = session.get("user_id")
    if not customer_id:
        return redirect(url_for("customer.dashboard"))
    filter_status = (request.args.get("filter") or "all").strip().lower()
    try:
        conn = get_connection(current_app.config)
        if filter_status == "active":
            ph = ",".join(["%s"] * len(ACTIVE_ORDER_STATUSES))
            with conn.cursor() as cursor:
                cursor.execute(
                    """SELECT o.id, o.customer_id, o.restaurant_id, o.status, o.created_at, r.name AS restaurant_name
                       FROM orders o
                       LEFT JOIN restaurants r ON o.restaurant_id = r.id
                       WHERE o.customer_id = %s AND (o.status IN ("""
                    + ph
                    + """) OR o.status = 'pending')
                       ORDER BY o.created_at DESC""",
                    (customer_id,) + ACTIVE_ORDER_STATUSES,
                )
                rows = cursor.fetchall()
        elif filter_status == "delivered":
            with conn.cursor() as cursor:
                cursor.execute(
                    """SELECT o.id, o.customer_id, o.restaurant_id, o.status, o.created_at, r.name AS restaurant_name
                   FROM orders o
                   LEFT JOIN restaurants r ON o.restaurant_id = r.id
                   WHERE o.customer_id = %s AND o.status = 'Delivered'
                   ORDER BY o.created_at DESC""",
                    (customer_id,),
                )
                rows = cursor.fetchall()
        elif filter_status == "cancelled":
            with conn.cursor() as cursor:
                cursor.execute(
                    """SELECT o.id, o.customer_id, o.restaurant_id, o.status, o.created_at, r.name AS restaurant_name
                   FROM orders o
                   LEFT JOIN restaurants r ON o.restaurant_id = r.id
                   WHERE o.customer_id = %s AND o.status = 'Cancelled'
                   ORDER BY o.created_at DESC""",
                    (customer_id,),
                )
                rows = cursor.fetchall()
        else:
            with conn.cursor() as cursor:
                cursor.execute(
                    """SELECT o.id, o.customer_id, o.restaurant_id, o.status, o.created_at, r.name AS restaurant_name
                   FROM orders o
                   LEFT JOIN restaurants r ON o.restaurant_id = r.id
                   WHERE o.customer_id = %s
                   ORDER BY o.created_at DESC""",
                    (customer_id,),
                )
                rows = cursor.fetchall()
        orders = []
        for r in rows:
            o = order_from_row(r)
            o["restaurant_name"] = r.get("restaurant_name")
            if o.get("status") == "pending":
                o["status"] = ORDER_STATUS_PLACED
            orders.append(o)
        for o in orders:
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT id, order_id, menu_item_id, item_name, quantity, price FROM order_items WHERE order_id = %s",
                    (o["id"],),
                )
                o["line_items"] = [order_item_from_row(row) for row in cursor.fetchall()]
        conn.close()
    except pymysql.Error:
        orders = []
    return render_template(
        "customer/orders.html",
        orders=orders,
        filter_status=filter_status,
        title="My Orders",
    )


@customer_bp.route("/orders/<int:order_id>")
def order_detail(order_id):
    """Order detail with status. If status is Placed, show edit/cancel. Customer only."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    customer_id = session.get("user_id")
    if not customer_id:
        return redirect(url_for("customer.dashboard"))
    try:
        conn = get_connection(current_app.config)
        row = _get_order_for_customer(conn, order_id, customer_id)
        if not row:
            conn.close()
            flash("Order not found.", "error")
            return redirect(url_for("customer.orders_list"))
        order = order_from_row(row)
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, address, location FROM restaurants WHERE id = %s",
                (order["restaurant_id"],),
            )
            rest_row = cursor.fetchone()
        order["restaurant_name"] = rest_row.get("name") if rest_row else ""
        if order.get("delivery_partner_id"):
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT name FROM delivery_partners WHERE id = %s",
                    (order["delivery_partner_id"],),
                )
                dp_row = cursor.fetchone()
            order["delivery_partner_name"] = dp_row.get("name") if dp_row else None
        else:
            order["delivery_partner_name"] = None
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, order_id, menu_item_id, item_name, quantity, price FROM order_items WHERE order_id = %s",
                (order_id,),
            )
            order["line_items"] = [order_item_from_row(r) for r in cursor.fetchall()]
        total = sum((li.get("price") or 0) * (li.get("quantity") or 0) for li in order["line_items"])
        order["total"] = round(total, 2)
        # Normalize status display (pending -> Placed)
        if order.get("status") == "pending":
            order["status"] = ORDER_STATUS_PLACED
        order["can_edit"] = order.get("status") == EDITABLE_ORDER_STATUS
        conn.close()
    except pymysql.Error:
        flash("Error loading order.", "error")
        return redirect(url_for("customer.orders_list"))
    return render_template(
        "customer/order_detail.html",
        order=order,
        title="Order #%s" % order_id,
    )


@customer_bp.route("/orders/<int:order_id>/edit", methods=["POST"])
def order_edit(order_id):
    """Update order items only when status is Placed. Customer only."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    customer_id = session.get("user_id")
    if not customer_id:
        return redirect(url_for("customer.dashboard"))
    conn = None
    try:
        conn = get_connection(current_app.config)
        row = _get_order_for_customer(conn, order_id, customer_id)
        if not row:
            conn.close()
            flash("Order not found.", "error")
            return redirect(url_for("customer.orders_list"))
        status = row.get("status") or ""
        if status == "pending":
            status = EDITABLE_ORDER_STATUS
        if status != EDITABLE_ORDER_STATUS:
            conn.close()
            flash("This order can no longer be edited.", "error")
            return redirect(url_for("customer.order_detail", order_id=order_id))
        # Parse line items from form: line_items can be list of (menu_item_id, quantity)
        # Form: line_<menu_item_id> = quantity for existing; add_<menu_item_id> = quantity for new
        line_quantities = {}
        for key, value in request.form.items():
            if key.startswith("line_") and value:
                try:
                    mid = int(key[5:])
                    q = int(value)
                    if q > 0:
                        line_quantities[mid] = line_quantities.get(mid, 0) + q
                except ValueError:
                    pass
            elif key.startswith("add_") and value:
                try:
                    mid = int(key[4:])
                    q = int(value)
                    if q > 0:
                        line_quantities[mid] = line_quantities.get(mid, 0) + q
                except ValueError:
                    pass
        if not line_quantities:
            conn.close()
            flash("Order must have at least one item.", "error")
            return redirect(url_for("customer.order_detail", order_id=order_id))
        # Fetch item names and prices from menu_items for this restaurant
        restaurant_id = row.get("restaurant_id")
        ids = list(line_quantities.keys())
        placeholders = ",".join(["%s"] * len(ids))
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, price FROM menu_items WHERE restaurant_id = %s AND id IN (" + placeholders + ")",
                [restaurant_id] + ids,
            )
            menu_map = {r["id"]: r for r in cursor.fetchall()}
        # Validate all submitted menu_item_ids belong to this restaurant
        if set(line_quantities.keys()) != set(menu_map.keys()):
            conn.close()
            flash("Invalid items. Please try again.", "error")
            return redirect(url_for("customer.order_detail", order_id=order_id))
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM order_items WHERE order_id = %s", (order_id,))
            for mid, qty in line_quantities.items():
                m = menu_map.get(mid)
                if m and qty > 0:
                    cursor.execute(
                        "INSERT INTO order_items (order_id, menu_item_id, item_name, quantity, price) VALUES (%s, %s, %s, %s, %s)",
                        (order_id, mid, m["name"], qty, m["price"]),
                    )
            conn.commit()
        conn.close()
        flash("Order updated.", "success")
        return redirect(url_for("customer.orders_list"))
    except pymysql.Error:
        if conn:
            conn.rollback()
            conn.close()
        flash("Failed to update order.", "error")
    return redirect(url_for("customer.order_detail", order_id=order_id))


@customer_bp.route("/orders/<int:order_id>/cancel", methods=["POST"])
def order_cancel(order_id):
    """Cancel order (set status Cancelled) only when status is Placed. Customer only."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    customer_id = session.get("user_id")
    if not customer_id:
        return redirect(url_for("customer.dashboard"))
    conn = None
    try:
        conn = get_connection(current_app.config)
        row = _get_order_for_customer(conn, order_id, customer_id)
        if not row:
            conn.close()
            flash("Order not found.", "error")
            return redirect(url_for("customer.orders_list"))
        if (row.get("status") or "").strip() not in (ORDER_STATUS_PLACED, "pending"):
            conn.close()
            flash("This order can no longer be cancelled.", "error")
            return redirect(url_for("customer.order_detail", order_id=order_id))
        with conn.cursor() as cursor:
            cursor.execute("UPDATE orders SET status = %s WHERE id = %s", (ORDER_STATUS_CANCELLED, order_id))
            conn.commit()
        conn.close()
        flash("Order cancelled.", "success")
    except pymysql.Error:
        if conn:
            conn.rollback()
            conn.close()
        flash("Failed to cancel order.", "error")
    return redirect(url_for("customer.order_detail", order_id=order_id))


@customer_bp.route("/profile")
def profile():
    """View customer profile: name, email, account creation date. Customer only."""
    redirect_resp = _customer_guard()
    if redirect_resp:
        return redirect_resp
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("auth.login"))
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, email, role, created_at FROM users WHERE id = %s",
                (user_id,),
            )
            row = cursor.fetchone()
        conn.close()
    except pymysql.Error:
        row = None
    if not row:
        return redirect(url_for("customer.dashboard"))
    user = {
        "name": row.get("name"),
        "email": row.get("email"),
        "created_at": str(row.get("created_at")) if row.get("created_at") else None,
    }
    return render_template(
        "customer/profile.html",
        user=user,
        title="My Profile",
    )
