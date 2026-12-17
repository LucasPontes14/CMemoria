from flask_wtf import FlaskForm
from flask_pagedown.fields import PageDownField
from wtforms import SubmitField
from wtforms.validators import DataRequired


class ConteudoForm(FlaskForm):
    body = PageDownField("Conteúdo", validators=[DataRequired(message="Escreva o conteúdo.")])
    submit = SubmitField("Salvar conteúdo")
