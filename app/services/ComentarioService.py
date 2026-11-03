from app import db
from app.models import Comentario, Conteudo, Usuario
import sqlalchemy as sa

class ComentarioService():
    @staticmethod
    def criar_comentario(formulario, conteudo_id, usuario=None):
        autor = usuario
        postagem = db.session.get(Conteudo, conteudo_id)
        if not autor or not postagem:
            return False
        comentario = Comentario()
        formulario.populate_obj(comentario)
        comentario.usuario = autor
        comentario.conteudo = postagem
        db.session.add(comentario)
        db.session.commit()
        return True

    @staticmethod
    def listar_comentarios(conteudo_id):
        conteudo = Conteudo.query.get_or_404(conteudo_id)
        return conteudo.comentarios
        
    @staticmethod
    def editar_comentario():
        pass

    @staticmethod
    def excluir_comentario():
        pass