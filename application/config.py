"""
© 2025 Mulaijm Ali. All rights reserved.
Author: Mulaijm Ali
"""
import os

# Postgres settings
POSTGRES_USER = os.environ.get("POSTGRES_USER", "postgres")
POSTGRES_PASSWORD = os.environ.get("POSTGRES_PASSWORD", "password")
POSTGRES_DB = os.environ.get("POSTGRES_DB", "mystudy_db")
POSTGRES_HOST = os.environ.get("POSTGRES_HOST", "localhost")
POSTGRES_PORT = os.environ.get("POSTGRES_PORT", 5432)

# Construct DB URL
DATABASE_URL = f"postgresql+psycopg2://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"

# JWT settings
JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "supersecretjwtkey")
JWT_ALGORITHM = "HS256"
JWT_EXP_DELTA_SECONDS = 3600


def get_config():
    """
    Return a configuration object compatible with Flask's app.config.from_object()
    """
    class Config:
        DATABASE_URL = DATABASE_URL
        JWT_SECRET_KEY = JWT_SECRET_KEY
        JWT_ALGORITHM = JWT_ALGORITHM
        JWT_EXP_DELTA_SECONDS = JWT_EXP_DELTA_SECONDS

    return Config
