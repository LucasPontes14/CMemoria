from datetime import datetime, timezone
from app import db


def _agora_utc():
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Visita(db.Model):
    __table_args__ = (
        db.UniqueConstraint('usuario_id', 'localidade_id', name='uq_visita_usuario_localidade'),
    )
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)
    localidade_id = db.Column(db.Integer, db.ForeignKey('localidade.id'), nullable=False)
    data_hora = db.Column(db.DateTime, default=_agora_utc)
    usuario = db.relationship('Usuario', back_populates='visitas')
    localidade = db.relationship('Localidade', back_populates='visitas')
