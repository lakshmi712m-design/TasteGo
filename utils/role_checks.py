"""
Simple role checks for route protection.
Returns a redirect response if the user is not logged in or does not have the required role.
"""
from flask import flash, redirect, session, url_for


def require_role(allowed_role):
    """
    Check that the current user is logged in and has the given role.
    Call from within a route that has Flask app context.

    :param allowed_role: one of 'admin', 'restaurant_staff', 'delivery_partner', 'customer'
    :return: None if access allowed; otherwise a redirect response to return from the route.
    """
    if not session.get("user_id"):
        flash("Please log in to access this page.", "error")
        return redirect(url_for("auth.login"))
    if session.get("role") != allowed_role:
        flash("You do not have access to this page.", "error")
        return redirect(url_for(get_dashboard_route_for_role(session.get("role"))))
    return None


def get_dashboard_route_for_role(role):
    """
    Return the route name (endpoint) for the dashboard of the given role.
    Used for redirect after login and for navbar links.

    :param role: user role string
    :return: endpoint string e.g. 'main.admin_dashboard'
    """
    dashboards = {
        "admin": "admin.dashboard",
        "restaurant_staff": "restaurant.dashboard",
        "delivery_partner": "main.delivery_dashboard",
        "customer": "customer.dashboard",
    }
    return dashboards.get(role, "main.index")
