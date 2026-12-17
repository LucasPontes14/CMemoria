from app import db
from app.models import Conteudo, Localidade
from app.monumentos import MONUMENTOS_POR_SLUG
from app.conteudos_iniciais import CONTEUDOS
from sqlalchemy.exc import IntegrityError


class ConteudoService():
    @staticmethod
    def buscar(slug):
        return Conteudo.query.filter_by(slug=slug).first()

    @staticmethod
    def texto(slug):
        conteudo = ConteudoService.buscar(slug)
        if conteudo and conteudo.body:
            return conteudo.body
        return CONTEUDOS.get(slug, "")

    @staticmethod
    def _vincular_localidade(conteudo):
        localidade = Localidade.query.filter_by(slug=conteudo.slug).first()
        if localidade and not localidade.conteudo_id:
            localidade.conteudo_id = conteudo.id

    @staticmethod
    def obter_ou_criar(slug, texto=None):
        if texto is None:
            texto = CONTEUDOS.get(slug, "")
        conteudo = ConteudoService.buscar(slug)
        if conteudo:
            if not conteudo.body and texto:
                conteudo.body = texto
                db.session.commit()
            return conteudo
        conteudo = Conteudo(title=MONUMENTOS_POR_SLUG[slug]["nome"], slug=slug, body=texto)
        db.session.add(conteudo)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return ConteudoService.buscar(slug)
        ConteudoService._vincular_localidade(conteudo)
        db.session.commit()
        return conteudo

    @staticmethod
    def salvar(conteudo, texto):
        try:
            conteudo.body = texto
            db.session.commit()
            return True
        except Exception as e:
            db.session.rollback()
            print(e)
            return False
