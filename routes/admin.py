"""
Admin routes: dashboard, users list, restaurants list, delivery partners list,
restaurant add/edit/status, delivery partner add/edit/status. All routes require role = admin.
"""
import pymysql
from werkzeug.security import generate_password_hash

from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for

from config import get_connection
from models.delivery_partner import from_row as delivery_partner_from_row
from models.restaurant import from_row as restaurant_from_row
from models.user import from_row as user_from_row
from utils.role_checks import require_role


def _get_user_by_email(conn, email):
    """Return user row by email or None."""
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT id, name, email, password, role FROM users WHERE email = %s",
            (email.strip().lower(),),
        )
        return cursor.fetchone()

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def _admin_guard():
    """Return redirect response if current user is not admin; else None."""
    return require_role("admin")


@admin_bp.route("/dashboard")
def dashboard():
    """Admin home page: welcome message and links to users, restaurants, delivery partners."""
    redirect_resp = _admin_guard()
    if redirect_resp:
        return redirect_resp
    return render_template("admin/dashboard.html", title="Admin Dashboard")


@admin_bp.route("/users")
def users_list():
    """List all users (name, email, role, created_at). Admin only."""
    redirect_resp = _admin_guard()
    if redirect_resp:
        return redirect_resp
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, email, role, created_at FROM users ORDER BY created_at DESC"
            )
            rows = cursor.fetchall()
        conn.close()
        users = [user_from_row(r) for r in rows]
    except pymysql.Error:
        users = []
    return render_template("admin/users.html", users=users, title="Users")


@admin_bp.route("/restaurants")
def restaurants_list():
    """List all restaurants. Admin only."""
    redirect_resp = _admin_guard()
    if redirect_resp:
        return redirect_resp
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, address, location, status, created_at FROM restaurants ORDER BY name"
            )
            rows = cursor.fetchall()
        conn.close()
        restaurants = [restaurant_from_row(r) for r in rows]
    except pymysql.Error:
        restaurants = []
    return render_template("admin/restaurants.html", restaurants=restaurants, title="Restaurants")


def _get_restaurant_by_id(conn, restaurant_id):
    """Return restaurant row by id or None."""
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT id, name, address, location, status, created_at FROM restaurants WHERE id = %s",
            (restaurant_id,),
        )
        return cursor.fetchone()


@admin_bp.route("/restaurants/add", methods=["GET", "POST"])
def restaurant_add():
    """Add a new restaurant. Admin only. Default status = active."""
    redirect_resp = _admin_guard()
    if redirect_resp:
        return redirect_resp
    if request.method == "GET":
        return render_template("admin/restaurant_form.html", restaurant=None, title="Add Restaurant")
    name = (request.form.get("name") or "").strip()
    address = (request.form.get("address") or "").strip()
    location = (request.form.get("location") or "").strip()
    if not name:
        flash("Restaurant name is required.", "error")
        return render_template(
            "admin/restaurant_form.html",
            restaurant={"name": name, "address": address, "location": location},
            title="Add Restaurant",
        )
    if not address:
        flash("Address is required.", "error")
        return render_template(
            "admin/restaurant_form.html",
            restaurant={"name": name, "address": address, "location": location},
            title="Add Restaurant",
        )
    if not location:
        flash("Location is required.", "error")
        return render_template(
            "admin/restaurant_form.html",
            restaurant={"name": name, "address": address, "location": location},
            title="Add Restaurant",
        )
    conn = None
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO restaurants (name, address, location, status) VALUES (%s, %s, %s, 'active')",
                (name, address, location),
            )
            conn.commit()
        conn.close()
        flash("Restaurant added successfully.", "success")
        return redirect(url_for("admin.restaurants_list"))
    except pymysql.Error:
        if conn is not None:
            conn.rollback()
            conn.close()
        flash("Failed to add restaurant. Please try again.", "error")
        return render_template(
            "admin/restaurant_form.html",
            restaurant={"name": name, "address": address, "location": location},
            title="Add Restaurant",
        )


@admin_bp.route("/restaurants/<int:restaurant_id>/edit", methods=["GET", "POST"])
def restaurant_edit(restaurant_id):
    """Edit existing restaurant (name, address, location). Admin only."""
    redirect_resp = _admin_guard()
    if redirect_resp:
        return redirect_resp
    try:
        conn = get_connection(current_app.config)
        restaurant_row = _get_restaurant_by_id(conn, restaurant_id)
        conn.close()
    except pymysql.Error:
        restaurant_row = None
    if not restaurant_row:
        flash("Restaurant not found.", "error")
        return redirect(url_for("admin.restaurants_list"))
    restaurant = restaurant_from_row(restaurant_row)
    if request.method == "GET":
        return render_template(
            "admin/restaurant_form.html",
            restaurant=restaurant,
            title="Edit Restaurant",
        )
    name = (request.form.get("name") or "").strip()
    address = (request.form.get("address") or "").strip()
    location = (request.form.get("location") or "").strip()
    if not name:
        flash("Restaurant name is required.", "error")
        return render_template(
            "admin/restaurant_form.html",
            restaurant={"id": restaurant_id, "name": name, "address": address, "location": location},
            title="Edit Restaurant",
        )
    if not address:
        flash("Address is required.", "error")
        return render_template(
            "admin/restaurant_form.html",
            restaurant={"id": restaurant_id, "name": name, "address": address, "location": location},
            title="Edit Restaurant",
        )
    if not location:
        flash("Location is required.", "error")
        return render_template(
            "admin/restaurant_form.html",
            restaurant={"id": restaurant_id, "name": name, "address": address, "location": location},
            title="Edit Restaurant",
        )
    conn = None
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE restaurants SET name = %s, address = %s, location = %s WHERE id = %s",
                (name, address, location, restaurant_id),
            )
            conn.commit()
        conn.close()
        flash("Restaurant updated successfully.", "success")
        return redirect(url_for("admin.restaurants_list"))
    except pymysql.Error:
        if conn is not None:
            conn.rollback()
            conn.close()
        flash("Failed to update restaurant. Please try again.", "error")
        return render_template(
            "admin/restaurant_form.html",
            restaurant={"id": restaurant_id, "name": name, "address": address, "location": location},
            title="Edit Restaurant",
        )


@admin_bp.route("/restaurants/<int:restaurant_id>/status", methods=["POST"])
def restaurant_toggle_status(restaurant_id):
    """Set restaurant status to active or inactive. Admin only."""
    redirect_resp = _admin_guard()
    if redirect_resp:
        return redirect_resp
    new_status = (request.form.get("status") or "").strip().lower()
    if new_status not in ("active", "inactive"):
        flash("Invalid status.", "error")
        return redirect(url_for("admin.restaurants_list"))
    conn = None
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE restaurants SET status = %s WHERE id = %s",
                (new_status, restaurant_id),
            )
            conn.commit()
        conn.close()
        flash(f"Restaurant marked as {new_status}.", "success")
    except pymysql.Error:
        if conn is not None:
            conn.rollback()
            conn.close()
        flash("Failed to update status.", "error")
    return redirect(url_for("admin.restaurants_list"))


@admin_bp.route("/delivery-partners")
def delivery_partners_list():
    """List all delivery partners with email from users. Admin only."""
    redirect_resp = _admin_guard()
    if redirect_resp:
        return redirect_resp
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                """SELECT dp.id, dp.name, dp.user_id, dp.delivery_area, dp.status, dp.created_at, u.email
                   FROM delivery_partners dp
                   JOIN users u ON dp.user_id = u.id
                   ORDER BY dp.name"""
            )
            rows = cursor.fetchall()
        conn.close()
        delivery_partners = [delivery_partner_from_row(r, include_email=True) for r in rows]
    except pymysql.Error:
        delivery_partners = []
    return render_template(
        "admin/delivery_partners.html",
        delivery_partners=delivery_partners,
        title="Delivery Partners",
    )


def _get_delivery_partner_by_id(conn, dp_id):
    """Return delivery partner row by id (with email from users) or None."""
    with conn.cursor() as cursor:
        cursor.execute(
            """SELECT dp.id, dp.name, dp.user_id, dp.delivery_area, dp.status, dp.created_at, u.email
               FROM delivery_partners dp
               JOIN users u ON dp.user_id = u.id
               WHERE dp.id = %s""",
            (dp_id,),
        )
        return cursor.fetchone()


@admin_bp.route("/delivery-partners/add", methods=["GET", "POST"])
def delivery_partner_add():
    """Add delivery partner: create user (email, password) then delivery_partners row. Admin only."""
    redirect_resp = _admin_guard()
    if redirect_resp:
        return redirect_resp
    if request.method == "GET":
        return render_template(
            "admin/delivery_partner_form.html",
            delivery_partner=None,
            title="Add Delivery Partner",
        )
    name = (request.form.get("name") or "").strip()
    email = (request.form.get("email") or "").strip().lower()
    password = request.form.get("password") or ""
    confirm_password = request.form.get("confirm_password") or ""
    delivery_area = (request.form.get("delivery_area") or "").strip()
    ctx = {"name": name, "email": email, "delivery_area": delivery_area}
    if not name:
        flash("Name is required.", "error")
        return render_template("admin/delivery_partner_form.html", delivery_partner=ctx, title="Add Delivery Partner")
    if not email:
        flash("Email is required.", "error")
        return render_template("admin/delivery_partner_form.html", delivery_partner=ctx, title="Add Delivery Partner")
    if not password:
        flash("Password is required.", "error")
        return render_template("admin/delivery_partner_form.html", delivery_partner=ctx, title="Add Delivery Partner")
    if not confirm_password:
        flash("Please confirm your password.", "error")
        return render_template("admin/delivery_partner_form.html", delivery_partner=ctx, title="Add Delivery Partner")
    if password != confirm_password:
        flash("Password and confirm password do not match.", "error")
        return render_template("admin/delivery_partner_form.html", delivery_partner=ctx, title="Add Delivery Partner")
    if not delivery_area:
        flash("Delivery area is required.", "error")
        return render_template("admin/delivery_partner_form.html", delivery_partner=ctx, title="Add Delivery Partner")
    conn = None
    try:
        conn = get_connection(current_app.config)
        existing = _get_user_by_email(conn, email)
        if existing:
            conn.close()
            flash("An account with this email already exists.", "error")
            return render_template("admin/delivery_partner_form.html", delivery_partner=ctx, title="Add Delivery Partner")
        password_hash = generate_password_hash(password, method="pbkdf2:sha256")
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, 'delivery_partner')",
                (name, email, password_hash),
            )
            user_id = cursor.lastrowid
            cursor.execute(
                "INSERT INTO delivery_partners (name, user_id, delivery_area, status) VALUES (%s, %s, %s, 'active')",
                (name, user_id, delivery_area),
            )
            conn.commit()
        conn.close()
        flash("Delivery partner added successfully. They can log in with the provided email and password.", "success")
        return redirect(url_for("admin.delivery_partners_list"))
    except pymysql.Error:
        if conn is not None:
            conn.rollback()
            conn.close()
        flash("Failed to add delivery partner. Please try again.", "error")
        return render_template("admin/delivery_partner_form.html", delivery_partner=ctx, title="Add Delivery Partner")


@admin_bp.route("/delivery-partners/<int:dp_id>/edit", methods=["GET", "POST"])
def delivery_partner_edit(dp_id):
    """Edit delivery partner: name, delivery_area, status only. No email/password. Admin only."""
    redirect_resp = _admin_guard()
    if redirect_resp:
        return redirect_resp
    try:
        conn = get_connection(current_app.config)
        row = _get_delivery_partner_by_id(conn, dp_id)
        conn.close()
    except pymysql.Error:
        row = None
    if not row:
        flash("Delivery partner not found.", "error")
        return redirect(url_for("admin.delivery_partners_list"))
    dp = delivery_partner_from_row(row, include_email=True)
    if request.method == "GET":
        return render_template(
            "admin/delivery_partner_edit.html",
            delivery_partner=dp,
            title="Edit Delivery Partner",
        )
    name = (request.form.get("name") or "").strip()
    delivery_area = (request.form.get("delivery_area") or "").strip()
    status = (request.form.get("status") or "").strip().lower()
    if not name:
        flash("Name is required.", "error")
        return render_template(
            "admin/delivery_partner_edit.html",
            delivery_partner={"id": dp_id, "name": name, "delivery_area": delivery_area, "status": status, "email": dp.get("email")},
            title="Edit Delivery Partner",
        )
    if not delivery_area:
        flash("Delivery area is required.", "error")
        return render_template(
            "admin/delivery_partner_edit.html",
            delivery_partner={"id": dp_id, "name": name, "delivery_area": delivery_area, "status": status, "email": dp.get("email")},
            title="Edit Delivery Partner",
        )
    if status not in ("active", "inactive"):
        flash("Please select a valid status.", "error")
        return render_template(
            "admin/delivery_partner_edit.html",
            delivery_partner={"id": dp_id, "name": name, "delivery_area": delivery_area, "status": status or dp.get("status"), "email": dp.get("email")},
            title="Edit Delivery Partner",
        )
    conn = None
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE delivery_partners SET name = %s, delivery_area = %s, status = %s WHERE id = %s",
                (name, delivery_area, status, dp_id),
            )
            conn.commit()
        conn.close()
        flash("Delivery partner updated successfully.", "success")
        return redirect(url_for("admin.delivery_partners_list"))
    except pymysql.Error:
        if conn is not None:
            conn.rollback()
            conn.close()
        flash("Failed to update delivery partner. Please try again.", "error")
        return render_template(
            "admin/delivery_partner_edit.html",
            delivery_partner={"id": dp_id, "name": name, "delivery_area": delivery_area, "status": status, "email": dp.get("email")},
            title="Edit Delivery Partner",
        )


@admin_bp.route("/delivery-partners/<int:dp_id>/status", methods=["POST"])
def delivery_partner_toggle_status(dp_id):
    """Set delivery partner status to active or inactive. Admin only."""
    redirect_resp = _admin_guard()
    if redirect_resp:
        return redirect_resp
    new_status = (request.form.get("status") or "").strip().lower()
    if new_status not in ("active", "inactive"):
        flash("Invalid status.", "error")
        return redirect(url_for("admin.delivery_partners_list"))
    conn = None
    try:
        conn = get_connection(current_app.config)
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE delivery_partners SET status = %s WHERE id = %s",
                (new_status, dp_id),
            )
            conn.commit()
        conn.close()
        flash(f"Delivery partner marked as {new_status}.", "success")
    except pymysql.Error:
        if conn is not None:
            conn.rollback()
            conn.close()
        flash("Failed to update status.", "error")
    return redirect(url_for("admin.delivery_partners_list"))
