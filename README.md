# Readme.md

## CMemória

O projeto foca na exibição e transmissão da história de vários monumentos de Ceará-Mirim, que, em conjunto, ajudam a contar a história da cidade, que se encontra hoje invisibilizada.
O projeto foi desenvolvido como Projeto Integrador do curso Integrado em Informática do IFRN, que busca unir as habilidades aprendidas na disciplina de Programação Para Internet com os conceitos da disciplina de História e Cultura e com elementos praticados nas disciplina de Artes I e Artes II.

---

## Tecnologias:

- Python;
- Flask;
- Flask WTF e WTForms;
- Flask-SQLAlchemy;
- Flask PageDown
- SQLAlchemy;
- MySQL;
- HTML;
- CSS;
- JavaScript;
- Bootstrap;
- Figma;
- Vercel;
- Supabase;
- Rich Text.

---

## Pré-requisitos:

- Python 3.12 ou superior;
- MySQL Server em execução;
- Banco de dados db_portal_cm criado no MySQL;
- Usuário do MySQL com permissão para acessar esse banco.

---

## Instalação:

Crie um ambiente virtual:

`python -m venv .venv`

`source .venv/bin/activate #Linux/macOS
.venv\Scripts\activate  #Windows`

Instale as dependências declaradas e os drivers usados pela aplicação:

`pip install -r requirements.txt
 pip install flask-pagedown`

---

## Configuração do banco:

Crie o banco:

`CREATE DATABASE 'db_portal_cm';`
Por padrão o banco utiliza:

`DB_USERNAME=root
 DB_PASSWORD=labinfo`

---

## Executando o Projeto:

Com o ambiente virtual ativado, execute:

`flask run --debug`

Acesse localmente no navegador: http://127.0.0.1.5000/ .

Ou, acesse pela nuvem: 

---

## Estrutura do projeto

```
app_flask/
├── app/
│   ├── forms/       # Formulários WTForms
│   ├── models/      # Modelos do banco de dados
│   ├── services/    # Regras de negócio e acesso aos dados
│   ├── static/      # CSS, JavaScript, imagens e fontes
│   ├── templates/   # Templates Jinja2
│   └── routes.py    # Rotas da aplicação
├── migrations       # Controle de versão do banco de dados
├── config.py        # Configurações do banco e da aplicaçã0
├── requirements.txt # Dependências Python
└── run.py           # Ponto de entrada da aplicação
```

---

## Observações

- Não versione credenciais reais nem o arquivo `.env`.
- Altere `SECRET_KEY` em `config.py` antes de utilizar a aplicação em produção.
- O servidor Flask é destinado para desenvolvimento local.

---

## Solucão de Problemas

- **Erro de conexão com o MySQL**: confirme se o serviço e o banco `2026-info3m` estão disponíveis, e se `DB_NAME`, `DB_USERNAME` e `DB_PASSWORD` estão corretos.
- **Porta 5000 ocupada**: encerre o processo que a utiliza antes de iniciar a aplicação
- **Erro de execução do projeto através da nuvem**: Caso o projeto não rode ao ser executado pela nuvem, verifique se a rede wi-fi suporta a plataforma supabase.

---

## Licença

Este projeto inclui recursos visuais baseados no template [Start Bootstrap SB Admin 2](https://startbootstrap.com/theme/sb-admin-2), cuja licença está disponível em `startbootstrap-sb-admin-2-gh-pages/LICENSE`.
