"""
Main routes - home, db-test, and role-specific dashboard placeholders.
"""
import pymysql

from flask import Blueprint, current_app, jsonify, render_template

from config import get_connection
from models.connection_test import from_row
from utils.role_checks import require_role

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    """Home - renders the base layout with a welcome message."""
    return render_template("index.html")


# --- Role-protected dashboard routes (placeholder; no dashboard features yet) ---


@main_bp.route("/delivery/dashboard")
def delivery_dashboard():
    """Delivery dashboard - delivery_partner only."""
    redirect_resp = require_role("delivery_partner")
    if redirect_resp:
        return redirect_resp
    return render_template("delivery/dashboard.html", role="delivery_partner", title="Delivery Dashboard")


@main_bp.route("/db-test")
def db_test():
    """
    Verify database connectivity: insert a test record, retrieve all records,
    return them as JSON. Handles connection errors gracefully.
    """
    try:
        conn = get_connection(current_app.config)
    except pymysql.Error as e:
        return jsonify({"error": "Database connection failed", "detail": str(e)}), 503
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO connection_test (name) VALUES (%s)",
                ("DB test record",),
            )
            conn.commit()
            cursor.execute("SELECT id, name, created_at FROM connection_test ORDER BY id DESC")
            rows = cursor.fetchall()
        records = [from_row(r) for r in rows]
        return jsonify({"status": "ok", "records": records})
    except pymysql.Error as e:
        conn.rollback()
        return jsonify({"error": "Database operation failed", "detail": str(e)}), 500
    finally:
        conn.close()
