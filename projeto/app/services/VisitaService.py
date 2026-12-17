from app import db
from app.models import Conteudo, Localidade, Visita
from app.monumentos import MONUMENTOS_POR_SLUG
import sqlalchemy as sa
from sqlalchemy.exc import IntegrityError


class VisitaService():
    NOVA = "nova"
    REPETIDA = "repetida"

    @staticmethod
    def obter_localidade(slug):
        localidade = Localidade.query.filter_by(slug=slug).first()
        if localidade:
            return localidade
        conteudo = Conteudo.query.filter_by(slug=slug).first()
        localidade = Localidade(slug=slug, nome=MONUMENTOS_POR_SLUG[slug]["nome"], conteudo_id=conteudo.id if conteudo else None)
        db.session.add(localidade)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            localidade = Localidade.query.filter_by(slug=slug).first()
        return localidade

    @staticmethod
    def registrar(usuario, slug):
        if slug not in MONUMENTOS_POR_SLUG:
            return None
        localidade = VisitaService.obter_localidade(slug)
        ja_visitou = Visita.query.filter_by(usuario_id=usuario.id, localidade_id=localidade.id).first()
        if ja_visitou:
            return VisitaService.REPETIDA
        db.session.add(Visita(usuario_id=usuario.id, localidade_id=localidade.id))
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return VisitaService.REPETIDA
        return VisitaService.NOVA

    @staticmethod
    def visitas_do_usuario(usuario):
        query = (
            sa.select(Localidade.slug, Visita.data_hora)
            .join(Visita, Visita.localidade_id == Localidade.id)
            .where(Visita.usuario_id == usuario.id)
        )
        return {slug: data for slug, data in db.session.execute(query)}
