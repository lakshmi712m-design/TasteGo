"""
Application configuration.
Loads environment variables and defines base Flask settings.
Database connection is created here using DB_* config.
"""
import os
from pathlib import Path

import pymysql


def load_env():
    """Load environment variables from .env file if present."""
    env_path = Path(__file__).resolve().parent / ".env"
    if env_path.exists():
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, _, value = line.partition("=")
                    os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env()


class Config:
    """Base configuration."""

    # Flask
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")
    DEBUG = os.environ.get("DEBUG", "true").lower() in ("true", "1", "yes")

    # MySQL database
    DB_HOST = os.environ.get("MYSQL_HOST", "localhost")
    DB_PORT = os.environ.get("MYSQL_PORT", "3306")
    DB_USER = os.environ.get("MYSQL_USER", "TasteGo_user")
    DB_PASSWORD = os.environ.get("MYSQL_PASSWORD", "TasteGo")
    DB_NAME = os.environ.get("MYSQL_DATABASE", "tastego_db")


def get_connection(config):
    """
    Create and return a MySQL database connection using the given config dict.
    Config must have DB_HOST, DB_USER, DB_PASSWORD, DB_NAME.

    :param config: dict (e.g. flask app.config)
    :return: pymysql connection (DictCursor)
    :raises: pymysql.Error on connection failure
    """
    return pymysql.connect(
        host=config["DB_HOST"],
        port=int(config["DB_PORT"]),  
        user=config["DB_USER"],
        password=config["DB_PASSWORD"],
        database=config["DB_NAME"],
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False,
    )
