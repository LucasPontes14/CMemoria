import os
from urllib.parse import quote_plus


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "chave-secreta")

    CURRENT_DATABASE = os.getenv("CURRENT_DATABASE", "postgresql").lower()
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_USERNAME = os.getenv("DB_USERNAME", "postgres")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "postgres")
    SQLITE_DATABASE_PATH = os.getenv("SQLITE_DATABASE_PATH", "app.db")

    DATABASE_URL = os.getenv("DATABASE_URL")

    if DATABASE_URL:
        SQLALCHEMY_DATABASE_URI = DATABASE_URL
    elif CURRENT_DATABASE == "sqlite":
        SQLALCHEMY_DATABASE_URI = f"sqlite:///{SQLITE_DATABASE_PATH}"
    elif CURRENT_DATABASE == "mysql":
        SQLALCHEMY_DATABASE_URI = (
            f"mysql+mysqlconnector://{DB_USERNAME}:{quote_plus(DB_PASSWORD)}@"
            f"{DB_HOST}:{DB_PORT}/{DB_NAME}"
        )
    elif CURRENT_DATABASE == "postgresql":
        SQLALCHEMY_DATABASE_URI = (
            f"postgresql://{DB_USERNAME}:{quote_plus(DB_PASSWORD)}@"
            f"{DB_HOST}:{DB_PORT}/{DB_NAME}?sslmode=require"
        )
    else:
        raise ValueError(f"Banco de dados não suportado: {CURRENT_DATABASE}")

    SITE_URL = os.getenv("SITE_URL", "")

    _env_admins = [
        e.strip().lower()
        for e in os.getenv("ADMIN_EMAILS", "").split(",")
        if e.strip()
    ]
    ADMIN_EMAILS = _env_admins or [
        "salviano.lucas@escolar.ifrn.edu.br",
        "melo.carolina@escolar.ifrn.edu.br",
        "angela.pio@escolar.ifrn.edu.br",
    ]