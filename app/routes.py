from functools import wraps
from urllib.parse import urljoin, urlparse

import bleach
import markdown
from markupsafe import Markup

from app import app
from flask import (
    render_template, redirect, flash, request, url_for, session, abort, Response,
)
from flask_login import current_user, login_required, login_user, logout_user
from datetime import timedelta
from app.forms.LoginForm import LoginForm
from app.forms.UsuarioForm import UsuarioForm
from app.forms.DeletarContaForm import DeletarContaForm
from app.forms.ConteudoForm import ConteudoForm
from app.monumentos import MONUMENTOS, MONUMENTOS_POR_SLUG, buscar
from app.services.UsuarioService import UsuarioService
from app.services.AuthenticatioService import AuthenticationService
from app.services.QRCodeService import QRCodeService
from app.services.VisitaService import VisitaService
from app.services.ConteudoService import ConteudoService


@app.template_filter('data_br')
def data_br(valor):
    return (valor - timedelta(hours=3)).strftime('%d/%m/%Y às %H:%M') if valor else ''


TAGS_PERMITIDAS = ['p', 'br', 'hr', 'h2', 'h3', 'h4', 'strong', 'em', 'ul', 'ol', 'li', 'blockquote', 'a', 'img']
ATRIBUTOS_PERMITIDOS = {'a': ['href', 'title'], 'img': ['src', 'alt', 'title']}


@app.template_filter('markdown')
def markdown_filter(texto):
    html = markdown.markdown(texto or '')
    limpo = bleach.clean(html, tags=TAGS_PERMITIDAS, attributes=ATRIBUTOS_PERMITIDOS, strip=True)
    return Markup(bleach.linkify(limpo))


def admin_required(view):
    @wraps(view)
    @login_required
    def decorada(*args, **kwargs):
        if not current_user.is_admin:
            abort(403)
        return view(*args, **kwargs)
    return decorada


<<<<<<< HEAD
def _endereco_visita(slug):
    base = app.config.get('SITE_URL', '').rstrip('/')
    caminho = url_for('visitar', slug=slug)
    return base + caminho if base else url_for('visitar', slug=slug, _external=True)


=======
>>>>>>> eaa05b9c9c28c9daec05468b4fef5f19869924e9
def _pagina_monumento(slug):
    return render_template(f'{slug}.html', slug=slug, texto=ConteudoService.texto(slug))


def _destino_seguro(destino):
    if not destino:
        return None
    base = urlparse(request.host_url)
    alvo = urlparse(urljoin(request.host_url, destino))
    if alvo.scheme in ('http', 'https') and alvo.netloc == base.netloc:
        return destino
    return None


def _mensagem_visita(slug, resultado):
    nome = MONUMENTOS_POR_SLUG[slug]['nome']
    if resultado == VisitaService.NOVA:
        flash(f'Visita registrada: {nome}! Veja seu progresso no mapa da página inicial.', 'success')
    else:
        flash(f'Você já havia registrado a visita a {nome}.', 'success')


def _apos_autenticar():
    slug = session.pop('visita_pendente', None)
    if slug in MONUMENTOS_POR_SLUG:
        _mensagem_visita(slug, VisitaService.registrar(current_user, slug))
        return redirect(url_for(MONUMENTOS_POR_SLUG[slug]['endpoint']))
    return redirect(_destino_seguro(request.args.get('next')) or url_for('inicio'))


@app.route('/')
def inicio():
    visitados = set()
    if current_user.is_authenticated:
        visitados = set(VisitaService.visitas_do_usuario(current_user))
    return render_template('index.html', monumentos=MONUMENTOS, visitados=visitados, total=len(MONUMENTOS))

@app.route('/sobre.html')
def sobre():
    img = QRCodeService.gerar_qr_code("https://www.google.com.br")
    return render_template('sobre.html', qr_code=img)

@app.route('/santuario.html')
def santuario():
    return _pagina_monumento('santuario')

@app.route('/verde-nasce.html')
def verde_nasce():
    return _pagina_monumento('verde-nasce')

@app.route('/solar-antunes.html')
def solar_antunes():
    return _pagina_monumento('solar-antunes')

@app.route('/usina.html')
def sao_francisco():
    return _pagina_monumento('usina')

@app.route('/mercado-publico.html')
def mercado_publico():
    return _pagina_monumento('mercado-publico')

@app.route('/biblioteca-municipal.html')
def biblioteca_municipal():
    return _pagina_monumento('biblioteca-municipal')

@app.route('/museu-nilo-pereira.html')
def museu_nilo_pereira():
    return _pagina_monumento('museu-nilo-pereira')

@app.route('/estacao-ferroviaria.html')
def estacao_ferroviaria():
    return _pagina_monumento('estacao-ferroviaria')

@app.route('/contato.html')
def contato():
    return render_template('contato.html')


@app.route('/visitar/<slug>')
def visitar(slug):
    if slug not in MONUMENTOS_POR_SLUG:
        abort(404)
    if not current_user.is_authenticated:
        session['visita_pendente'] = slug
        flash('Entre ou crie sua conta para registrar a visita a este monumento.', 'success')
        return redirect(url_for('login'))
    _mensagem_visita(slug, VisitaService.registrar(current_user, slug))
    return redirect(url_for(MONUMENTOS_POR_SLUG[slug]['endpoint']))


@app.route('/qrcode/<slug>.png')
def qrcode_monumento(slug):
    if slug not in MONUMENTOS_POR_SLUG:
        abort(404)
<<<<<<< HEAD
    return Response(QRCodeService.gerar_png(_endereco_visita(slug)), mimetype='image/png')
=======
    base = app.config.get('SITE_URL', '').rstrip('/')
    caminho = url_for('visitar', slug=slug)
    endereco = base + caminho if base else url_for('visitar', slug=slug, _external=True)
    return Response(QRCodeService.gerar_png(endereco), mimetype='image/png')
>>>>>>> eaa05b9c9c28c9daec05468b4fef5f19869924e9


@app.route('/busca')
def busca():
    termo = request.args.get('q', '').strip()[:100]
    visitados = set(VisitaService.visitas_do_usuario(current_user)) if current_user.is_authenticated else set()
    return render_template('busca.html', termo=termo, resultados=buscar(termo), visitados=visitados)


@app.route('/login.html', methods=["GET", "POST"])
def login():
    formulario = LoginForm()
    if formulario.validate_on_submit():
        if AuthenticationService.login(formulario):
            flash("Login realizado com sucesso!", "success")
            return _apos_autenticar()
        flash("E-mail ou senha inválidos.", "error")
    return render_template("login.html", title="Login", form=formulario)

@app.route("/register.html", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("inicio"))
    formulario = UsuarioForm()
    if formulario.validate_on_submit():
        usuario = UsuarioService.register(formulario)
        if usuario is None:
            formulario.email.errors.append("Este e-mail já está cadastrado.")
        else:
            login_user(usuario)
            flash("Cadastro realizado com sucesso! Bem-vindo(a) ao CMemória.", "success")
            return _apos_autenticar()

    return render_template("register.html", title="Cadastro", form=formulario)

@app.route('/logout', methods=["POST"])
@login_required
def logout():
    logout_user()
    session.pop('visita_pendente', None)
    flash("Você saiu da sua conta.", "success")
    return redirect(url_for("inicio"))

@app.route('/conta.html', methods=["GET", "POST"])
@login_required
def conta():
    formulario = DeletarContaForm()
    if formulario.validate_on_submit():
        usuario = current_user._get_current_object()
        if not AuthenticationService.senha_confere(usuario, formulario.password.data):
            formulario.password.errors.append("Senha incorreta.")
        else:
            logout_user()
            if UsuarioService.remover_user(usuario):
                flash("Sua conta e seus dados foram excluídos.", "success")
            else:
                flash("Não foi possível excluir a conta. Tente novamente.", "error")
            return redirect(url_for("inicio"))
    visitas = VisitaService.visitas_do_usuario(current_user)
    return render_template("conta.html", title="Minha conta", form=formulario,
                           monumentos=MONUMENTOS, visitas=visitas, total=len(MONUMENTOS))


@app.route('/admin/conteudo/<slug>', methods=["GET", "POST"])
@admin_required
def editar_conteudo(slug):
    if slug not in MONUMENTOS_POR_SLUG:
        abort(404)
    conteudo = ConteudoService.obter_ou_criar(slug)
    formulario = ConteudoForm(obj=conteudo)
    if formulario.validate_on_submit():
        if ConteudoService.salvar(conteudo, formulario.body.data):
            flash("Conteúdo salvo com sucesso!", "success")
            return redirect(url_for(MONUMENTOS_POR_SLUG[slug]['endpoint']))
        flash("Não foi possível salvar o conteúdo.", "error")
    return render_template("editar-conteudo.html", form=formulario, monumento=MONUMENTOS_POR_SLUG[slug], slug=slug)
