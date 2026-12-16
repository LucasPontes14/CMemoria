from flask_wtf import FlaskForm
from wtforms import EmailField, PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length
from wtforms.validators import ValidationError
from app.services.UsuarioService import UsuarioService


class UsuarioForm(FlaskForm):
    username = StringField(
        "Nome completo",
        validators=[DataRequired(message="Campo obrigatório."), Length(max=120, message="Máximo de 120 caracteres.")],
    )
    email = EmailField(
        "Email",
        validators=[
            DataRequired(message="Campo obrigatório."),
            Email(message="Informe um e-mail válido."),
            Length(max=120, message="Máximo de 120 caracteres."),
        ],
    )
    password = PasswordField(
        "Senha",
        validators=[
            DataRequired(message="Campo obrigatório."),
            Length(min=6, max=128, message="A senha deve ter entre 6 e 128 caracteres."),
        ],
    )
    confirm_password = PasswordField(
        "Confirmar senha",
        validators=[
            DataRequired(message="Campo obrigatório."),
            EqualTo("password", message="As senhas não conferem."),
        ],
    )
    submit = SubmitField("Concluir cadastro")

    def validate_nome(self, field):
        field.data = " ".join((field.data or "").split())
        if not field.data:
            raise ValidationError("Campo obrigatório.")

    def validate_email(self, field):
        if not UsuarioService.checar_unicidade(field.data.strip().lower(), "email"):
            raise ValidationError("Este e-mail já está cadastrado.")
