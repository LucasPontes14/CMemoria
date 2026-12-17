from app import db
from flask import current_app
from flask_login import UserMixin


class Usuario(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120))
    email = db.Column(db.String(120), unique=True, index=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)

    visitas = db.relationship("Visita", back_populates="usuario", cascade="all, delete-orphan")
    comentarios = db.relationship("Comentario", back_populates="usuario", cascade="all, delete-orphan")
    
    @property
    def is_admin(self):
        return self.email in current_app.config["ADMIN_EMAILS"]
