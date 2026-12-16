from flask_wtf import FlaskForm
from wtforms import PasswordField, SubmitField
from wtforms.validators import DataRequired


class DeletarContaForm(FlaskForm):
    password = PasswordField("Confirme sua senha", validators=[DataRequired(message="Informe sua senha para confirmar.")])
    submit = SubmitField("Excluir minha conta")
