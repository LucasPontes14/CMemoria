from app import db


class Localidade(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    slug = db.Column(db.String(80), unique=True, nullable=False)
    nome = db.Column(db.String(120), nullable=False)
    endereco = db.Column(db.String(120))
    conteudo_id = db.Column(db.Integer, db.ForeignKey('conteudo.id'))
    visitas = db.relationship('Visita', back_populates='localidade', cascade="all, delete-orphan")
