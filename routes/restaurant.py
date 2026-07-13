"""
Restaurant staff dashboard: view restaurant details, menu items, incoming orders,
menu CRUD. All routes require role = restaurant_staff and session restaurant_id.
"""
import pymysql

from flask import Blueprint, current_app, flash, redirect, render_template, request, session, url_for

from config import get_connection
from models.menu_item import from_row as menu_item_from_row
from models.order import (
    ORDER_STATUS_OUT_FOR_DELIVERY,
    FINAL_ORDER_STATUSES,
    RESTAURANT_NEXT_STATUS,
    order_from_row,
    order_item_from_row,
)
from models.restaurant import from_row as restaurant_from_row
from utils.role_checks import require_role

restaurant_bp = Blueprint("restaurant", __name__, url_prefix="/restaurant")


def _restaurant_guard():
    """Return redirect if not restaurant_staff or no restaurant_id in session."""
    redirect_resp = require_role("restaurant_staff")
    if redirect_resp:
        return redirect_resp
    if not session.get("restaurant_id"):
        flash("You are not assigned to a restaurant. Contact admin.", "error")
        return redirect(url_for("main.index"))
    return None


def _get_restaurant(conn, restaurant_id):
    """Return restaurant row by id or None."""
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT id, name, address, location, status, created_at FROM restaurants WHERE id = %s",
            (restaurant_id,),
        )
        return cursor.fetchone()


@restaurant_bp.route("/dashboard")
def dashboard():
    """Restaurant home: overview and links to menu and orders."""
    redirect_resp = _restaurant_guard()
    if redirect_resp:
        return redirect_resp
    rid = session["restaurant_id"]
    try:
        conn = get_connection(current_app.config)
        row = _get_restaurant(conn, rid)
        conn.close()
    except pymysql.Error:
        row = None
    if not row:
        flash("Restaurant not found.", "error")
        return redirect(url_for("main.index"))
    restaurant = restaurant_from_row(row)
    return render_template(
        "restaurant/dashboard.html",
        restaurant=restaurant,
        title="Restaurant Dashboard",
    )


@restaurant_bp.route("/details")
def details():
    """View restaurant details (read-only)."""
    redirect_resp = _restaurant_guard()
    if redirect_resp:
        return redirect_resp
    rid = session["restaurant_id"]
    try:
        conn = get_connection(current_app.config)
        row = _get_restaurant(conn, rid)
        conn.close()
    except pymysql.Error:
        row = None
    if not row:
        flash("Restaurant not found.", "error")
        return redirect(url_for("main.index"))
    restaurant = restaurant_from_row(row)
    return render_template(
        "restaurant/details.html",
        restaurant=restaurant,
        title="Restaurant Details",
    )


def _get_menu_item_for_restaurant(conn, item_id, restaurant_id):
    """Return menu item row if it belongs to the restaurant, else None."""
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT id, restaurant_id, name, price, is_available, created_at FROM menu_items WHERE id = %s AND restaurant_id = %s",
            (item_id, restaurant_id),
        )
        return cursor.fetchone()


@restaurant_bp.route("/menu")
def menu_list():
    """View menu items for the restaurant with Edit/Delete actions."""
    redirect_resp = _restaurant_guard()
    if redirect_resp:
        return redirect_resp
    rid = session["restaurant_id"]
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, restaurant_id, name, price, is_available, created_at FROM menu_items WHERE restaurant_id = %s ORDER BY name",
                (rid,),
            )
            rows = cursor.fetchall()
        conn.close()
        menu_items = [menu_item_from_row(r) for r in rows]
    except pymysql.Error:
        menu_items = []
    return render_template(
        "restaurant/menu.html",
        menu_items=menu_items,
        title="Menu",
    )


@restaurant_bp.route("/menu/add", methods=["GET", "POST"])
def menu_item_add():
    """Add a new menu item. Restaurant staff only; linked to session restaurant."""
    redirect_resp = _restaurant_guard()
    if redirect_resp:
        return redirect_resp
    rid = session["restaurant_id"]
    if request.method == "GET":
        return render_template("restaurant/menu_item_form.html", item=None, title="Add Menu Item")
    name = (request.form.get("name") or "").strip()
    price_raw = (request.form.get("price") or "").strip()
    availability = (request.form.get("availability") or "").strip().lower()
    ctx = {"name": name, "price": price_raw, "availability": availability}
    if not name:
        flash("Item name is required.", "error")
        return render_template("restaurant/menu_item_form.html", item=ctx, title="Add Menu Item")
    if not price_raw:
        flash("Price is required.", "error")
        return render_template("restaurant/menu_item_form.html", item=ctx, title="Add Menu Item")
    try:
        price = float(price_raw)
        if price < 0:
            raise ValueError("negative")
    except ValueError:
        flash("Price must be a valid number.", "error")
        return render_template("restaurant/menu_item_form.html", item=ctx, title="Add Menu Item")
    if availability not in ("available", "unavailable"):
        flash("Please select availability status.", "error")
        return render_template("restaurant/menu_item_form.html", item=ctx, title="Add Menu Item")
    is_available = 1 if availability == "available" else 0
    conn = None
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO menu_items (restaurant_id, name, price, is_available) VALUES (%s, %s, %s, %s)",
                (rid, name, price, is_available),
            )
            conn.commit()
        conn.close()
        flash("Menu item added successfully.", "success")
        return redirect(url_for("restaurant.menu_list"))
    except pymysql.Error:
        if conn is not None:
            conn.rollback()
            conn.close()
        flash("Failed to add menu item. Please try again.", "error")
        return render_template("restaurant/menu_item_form.html", item=ctx, title="Add Menu Item")


@restaurant_bp.route("/menu/<int:item_id>/edit", methods=["GET", "POST"])
def menu_item_edit(item_id):
    """Edit menu item. Only items belonging to the staff's restaurant."""
    redirect_resp = _restaurant_guard()
    if redirect_resp:
        return redirect_resp
    rid = session["restaurant_id"]
    try:
        conn = get_connection(current_app.config)
        row = _get_menu_item_for_restaurant(conn, item_id, rid)
        conn.close()
    except pymysql.Error:
        row = None
    if not row:
        flash("Menu item not found.", "error")
        return redirect(url_for("restaurant.menu_list"))
    item = menu_item_from_row(row)
    if request.method == "GET":
        item["availability"] = "available" if item["is_available"] else "unavailable"
        return render_template("restaurant/menu_item_form.html", item=item, title="Edit Menu Item")
    name = (request.form.get("name") or "").strip()
    price_raw = (request.form.get("price") or "").strip()
    availability = (request.form.get("availability") or "").strip().lower()
    ctx = {"id": item_id, "name": name, "price": price_raw, "availability": availability}
    if not name:
        flash("Item name is required.", "error")
        return render_template("restaurant/menu_item_form.html", item=ctx, title="Edit Menu Item")
    if not price_raw:
        flash("Price is required.", "error")
        return render_template("restaurant/menu_item_form.html", item=ctx, title="Edit Menu Item")
    try:
        price = float(price_raw)
        if price < 0:
            raise ValueError("negative")
    except ValueError:
        flash("Price must be a valid number.", "error")
        return render_template("restaurant/menu_item_form.html", item=ctx, title="Edit Menu Item")
    if availability not in ("available", "unavailable"):
        flash("Please select availability status.", "error")
        return render_template("restaurant/menu_item_form.html", item=ctx, title="Edit Menu Item")
    is_available = 1 if availability == "available" else 0
    conn = None
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE menu_items SET name = %s, price = %s, is_available = %s WHERE id = %s AND restaurant_id = %s",
                (name, price, is_available, item_id, rid),
            )
            conn.commit()
        conn.close()
        flash("Menu item updated successfully.", "success")
        return redirect(url_for("restaurant.menu_list"))
    except pymysql.Error:
        if conn is not None:
            conn.rollback()
            conn.close()
        flash("Failed to update menu item. Please try again.", "error")
        return render_template("restaurant/menu_item_form.html", item=ctx, title="Edit Menu Item")


@restaurant_bp.route("/menu/<int:item_id>/delete", methods=["POST"])
def menu_item_delete(item_id):
    """Delete menu item. Only items belonging to the staff's restaurant."""
    redirect_resp = _restaurant_guard()
    if redirect_resp:
        return redirect_resp
    rid = session["restaurant_id"]
    conn = None
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM menu_items WHERE id = %s AND restaurant_id = %s",
                (item_id, rid),
            )
            conn.commit()
        conn.close()
        flash("Menu item deleted.", "success")
    except pymysql.Error:
        if conn is not None:
            conn.rollback()
            conn.close()
        flash("Failed to delete menu item.", "error")
    return redirect(url_for("restaurant.menu_list"))


@restaurant_bp.route("/orders")
def orders_list():
    """View incoming orders for the restaurant. Pass delivery partners for Out for Delivery assignment."""
    redirect_resp = _restaurant_guard()
    if redirect_resp:
        return redirect_resp
    rid = session["restaurant_id"]
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                """SELECT o.id, o.customer_id, o.restaurant_id, o.status, o.created_at, u.name AS customer_name
                   FROM orders o
                   JOIN users u ON o.customer_id = u.id
                   WHERE o.restaurant_id = %s
                   ORDER BY o.created_at DESC""",
                (rid,),
            )
            order_rows = cursor.fetchall()
        orders = [order_from_row(r) for r in order_rows]
        for o in orders:
            if o.get("status") == "pending":
                o["status"] = "Placed"
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT id, order_id, menu_item_id, item_name, quantity, price FROM order_items WHERE order_id = %s",
                    (o["id"],),
                )
                o["line_items"] = [order_item_from_row(r) for r in cursor.fetchall()]
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, delivery_area, status FROM delivery_partners WHERE status = 'active' ORDER BY name",
                (),
            )
            delivery_partners = cursor.fetchall()
        conn.close()
    except pymysql.Error:
        orders = []
        delivery_partners = []
    return render_template(
        "restaurant/orders.html",
        orders=orders,
        delivery_partners=delivery_partners,
        title="Incoming Orders",
    )


@restaurant_bp.route("/orders/<int:order_id>/status", methods=["POST"])
def order_update_status(order_id):
    """Update order status to next allowed. Restaurant staff only; no edit of items."""
    redirect_resp = _restaurant_guard()
    if redirect_resp:
        return redirect_resp
    rid = session["restaurant_id"]
    conn = None
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, restaurant_id, status FROM orders WHERE id = %s AND restaurant_id = %s",
                (order_id, rid),
            )
            row = cursor.fetchone()
        if not row:
            conn.close()
            flash("Order not found.", "error")
            return redirect(url_for("restaurant.orders_list"))
        current_status = (row.get("status") or "").strip()
        if current_status == "pending":
            current_status = "Placed"
        if current_status in FINAL_ORDER_STATUSES:
            conn.close()
            flash("This order can no longer be updated.", "error")
            return redirect(url_for("restaurant.orders_list"))
        next_status = RESTAURANT_NEXT_STATUS.get(current_status)
        if not next_status:
            conn.close()
            flash("Invalid status transition.", "error")
            return redirect(url_for("restaurant.orders_list"))
        delivery_partner_id = None
        if next_status == ORDER_STATUS_OUT_FOR_DELIVERY:
            delivery_partner_id = request.form.get("delivery_partner_id", type=int)
            if not delivery_partner_id:
                conn.close()
                flash("Please select a delivery partner for Out for Delivery.", "error")
                return redirect(url_for("restaurant.orders_list"))
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT id FROM delivery_partners WHERE id = %s AND status = 'active'",
                    (delivery_partner_id,),
                )
                if not cursor.fetchone():
                    conn.close()
                    flash("Invalid delivery partner.", "error")
                    return redirect(url_for("restaurant.orders_list"))
        with conn.cursor() as cursor:
            if delivery_partner_id is not None:
                cursor.execute(
                    "UPDATE orders SET status = %s, delivery_partner_id = %s WHERE id = %s",
                    (next_status, delivery_partner_id, order_id),
                )
            else:
                cursor.execute("UPDATE orders SET status = %s WHERE id = %s", (next_status, order_id))
            conn.commit()
        conn.close()
        flash("Order status updated to %s." % next_status, "success")
    except pymysql.OperationalError as e:
        if conn is not None:
            conn.rollback()
            conn.close()
        err = str(e).lower()
        if "delivery_partner_id" in err or "unknown column" in err:
            flash(
                "Update failed: orders table may be missing delivery_partner_id. "
                "Ensure database/db_schema.sql has been applied.",
                "error",
            )
        else:
            flash("Failed to update status: %s" % e, "error")
    except pymysql.Error:
        if conn is not None:
            conn.rollback()
            conn.close()
        flash("Failed to update status.", "error")
    return redirect(url_for("restaurant.orders_list"))
