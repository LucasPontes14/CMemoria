from app.models.usuario import Usuario
from flask_login import login_user
from werkzeug.security import check_password_hash


class AuthenticationService:
    @staticmethod
    def login(formulario):
        email = formulario.email.data.strip().lower()
        user = Usuario.query.filter_by(email=email).first()

        if user and check_password_hash(user.password_hash, formulario.password.data):
            remember = getattr(formulario, "remember_me", None)
            login_user(user, remember=bool(remember.data) if remember else False)
            return True

        return False

    @staticmethod
    def senha_confere(usuario, senha):
        return check_password_hash(usuario.password_hash, senha)
