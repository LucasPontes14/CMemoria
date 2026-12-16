from flask_wtf import FlaskForm
from wtforms import PasswordField, SubmitField, EmailField
from wtforms.validators import DataRequired, Email

class LoginForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired(message="Campo obrigatório."), Email(message="Informe um e-mail válido."), ])
    password = PasswordField("Senha", validators=[DataRequired(message="Campo obrigatório.")],)
    submit = SubmitField("Entrar")
