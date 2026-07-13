"""
Flask application factory / entry point.
Creates the app instance, loads config, initializes extensions, registers routes.
"""
from pathlib import Path
from datetime import datetime

from flask import Flask

from config import Config
# extensions initialized here when added in later tasks
from routes.admin import admin_bp
from routes.auth import auth_bp
from routes.customer import customer_bp
from routes.main import main_bp
from routes.restaurant import restaurant_bp

from dotenv import load_dotenv

load_dotenv()
# Database: routes use config.get_connection(current_app.config)


def create_app(config_class=Config):
    """Create and configure the Flask application."""
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="static",
        static_url_path="/static",
    )
    app.config.from_object(config_class)

    # Ensure we're using project root for templates/static
    root = Path(__file__).resolve().parent
    app.template_folder = str(root / "templates")
    app.static_folder = str(root / "static")

    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(restaurant_bp)
    app.register_blueprint(customer_bp)

    @app.context_processor
    def inject_now():
        return {"now": datetime.utcnow}

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=app.config.get("DEBUG", True), port=5001)
