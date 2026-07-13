"""
Authentication routes: registration, login, logout.
"""
import pymysql
from werkzeug.security import check_password_hash, generate_password_hash

from flask import Blueprint, current_app, flash, redirect, render_template, request, session, url_for

from config import get_connection
from models.user import REGISTRATION_ROLES
from utils.role_checks import get_dashboard_route_for_role

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


def _get_user_by_email(conn, email):
    """Return user row (dict) by email or None. Includes restaurant_id for restaurant_staff."""
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT id, name, email, password, role, restaurant_id, created_at FROM users WHERE email = %s",
            (email.strip().lower(),),
        )
        return cursor.fetchone()


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Render registration form (GET) or process registration (POST)."""
    if request.method == "GET":
        return render_template("register.html", roles=REGISTRATION_ROLES)

    name = (request.form.get("name") or "").strip()
    email = (request.form.get("email") or "").strip().lower()
    password = request.form.get("password") or ""
    confirm_password = request.form.get("confirm_password") or ""
    role = (request.form.get("role") or "").strip()

    # Required field validation
    if not name:
        flash("Name is required.", "error")
        return render_template("register.html", roles=REGISTRATION_ROLES, name=name, email=email, role=role)
    if not email:
        flash("Email is required.", "error")
        return render_template("register.html", roles=REGISTRATION_ROLES, name=name, email=email, role=role)
    if not password:
        flash("Password is required.", "error")
        return render_template("register.html", roles=REGISTRATION_ROLES, name=name, email=email, role=role)
    if not confirm_password:
        flash("Please confirm your password.", "error")
        return render_template("register.html", roles=REGISTRATION_ROLES, name=name, email=email, role=role)
    if password != confirm_password:
        flash("Password and confirm password do not match.", "error")
        return render_template("register.html", roles=REGISTRATION_ROLES, name=name, email=email, role=role)
    if role not in REGISTRATION_ROLES:
        flash("Please select a valid role.", "error")
        return render_template("register.html", roles=REGISTRATION_ROLES, name=name, email=email, role=role)

    try:
        conn = get_connection(current_app.config)
    except pymysql.Error:
        flash("Database error. Please try again later.", "error")
        return render_template("register.html", roles=REGISTRATION_ROLES, name=name, email=email, role=role)

    try:
        existing = _get_user_by_email(conn, email)
        if existing:
            conn.close()
            flash("An account with this email already exists.", "error")
            return render_template("register.html", roles=REGISTRATION_ROLES, name=name, email=email, role=role)

        password_hash = generate_password_hash(password, method="pbkdf2:sha256")
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, %s)",
                (name, email, password_hash, role),
            )
            conn.commit()
        conn.close()
        flash("Registration successful. You can now log in.", "success")
        return redirect(url_for("auth.login"))
    except pymysql.Error:
        conn.rollback()
        conn.close()
        flash("Registration failed. Please try again.", "error")
        return render_template("register.html", roles=REGISTRATION_ROLES, name=name, email=email, role=role)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Render login form (GET) or process login (POST)."""
    if request.method == "GET":
        return render_template("login.html")

    email = (request.form.get("email") or "").strip().lower()
    password = request.form.get("password") or ""

    if not email:
        flash("Email is required.", "error")
        return render_template("login.html", email=email)
    if not password:
        flash("Password is required.", "error")
        return render_template("login.html", email=email)

    try:
        conn = get_connection(current_app.config)
    except pymysql.Error:
        flash("Database error. Please try again later.", "error")
        return render_template("login.html", email=email)

    try:
        user = _get_user_by_email(conn, email)
        conn.close()
        if not user:
            flash("No account found with this email.", "error")
            return render_template("login.html", email=email)
        if not check_password_hash(user["password"], password):
            flash("Incorrect password.", "error")
            return render_template("login.html", email=email)

        session["user_id"] = user["id"]
        session["user_name"] = user["name"]
        session["role"] = user["role"]
        if user.get("role") == "restaurant_staff" and user.get("restaurant_id"):
            session["restaurant_id"] = user["restaurant_id"]
        flash("Login successful.", "success")
        return redirect(url_for(get_dashboard_route_for_role(user["role"])))
    except Exception:
        conn.close()
        flash("Login failed. Please try again.", "error")
        return render_template("login.html", email=email)


@auth_bp.route("/logout")
def logout():
    """Clear session and redirect to login."""
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("auth.login"))
