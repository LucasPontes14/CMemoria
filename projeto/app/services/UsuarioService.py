from app import db
from app.models import Usuario
import sqlalchemy as sa
from sqlalchemy.exc import IntegrityError
from werkzeug.security import generate_password_hash


class UsuarioService():
    @staticmethod
    def register(formulario):
        username = formulario.username.data.strip()
        email = formulario.email.data.strip().lower()
        senha_hash = generate_password_hash(formulario.password.data)
        novo_usuario = Usuario(username=username, email=email, password_hash=senha_hash)
        db.session.add(novo_usuario)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return None
        return novo_usuario

    @staticmethod
    def buscar_user(id):
        return db.session.get(Usuario, id)

    @staticmethod
    def listar_user():
        query = sa.select(Usuario)
        return db.session.scalars(query).all()

    @staticmethod
    def atualizar_user(usuario, form):
        try:
            form.populate_obj(usuario)
            db.session.commit()
            return True
        except Exception as e:
            db.session.rollback()
            print(e)
            return False

    @staticmethod
    def remover_user(usuario):
        try:
            db.session.delete(usuario)
            db.session.commit()
            return True
        except Exception as e:
            db.session.rollback()
            print(e)
            return False

    @staticmethod
    def checar_unicidade(campo, tipo):
        if tipo == 'email':
            return Usuario.query.filter_by(email=campo).first() is None
        return True
