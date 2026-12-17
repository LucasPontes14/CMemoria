import os
from urllib.parse import quote_plus

class Config:

    SECRET_KEY = os.getenv("SECRET_KEY", "chave-secreta")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "labinfo")
    DB_USERNAME = os.getenv("DB_USERNAME", "root")
    DB_NAME = "db_portal_cm"

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        f"mysql+mysqlconnector://{DB_USERNAME}:{quote_plus(DB_PASSWORD)}@localhost:3306/{DB_NAME}",
    )

    SITE_URL = os.getenv("SITE_URL", "")
    ADMIN_EMAILS = [e.strip().lower() for e in os.getenv("ADMIN_EMAILS", "").split(",") if e.strip()]

    ADMIN_EMAILS = ["salviano.lucas@escolar.ifrn.edu.br", "melo.carolina@escolar.ifrn.edu.br", "angela.pio@escolar.ifrn.edu.br"]