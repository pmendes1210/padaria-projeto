# 🥖 Padaria Pão Dourado — Site em Django

Projeto universitário: site de uma padaria (fictícia) desenvolvido com **Django 4.2+**, **Bootstrap 5**, HTML5 e CSS3.
O cliente consulta o catálogo, monta o carrinho e confirma o pedido para **retirada no balcão**, reduzindo filas e deslocamentos.

## Funcionalidades

- Página inicial com logo, banner, benefícios e destaques
- Catálogo com busca, cards e página de detalhes do produto
- Carrinho de compras (sessão) com controle de estoque e finalização do pedido
- Página institucional e página de contato (mensagens salvas no banco)
- Painel administrativo (Django Admin) para produtos, preços, estoque e mensagens
- Layout responsivo (celular, tablet e computador)

## Como rodar localmente

Pré-requisito: **Python 3.10+** (no Windows, marque "Add Python to PATH" na instalação).

```bash
# 1) Ambiente virtual
python -m venv venv
venv\Scripts\activate            # Windows
# source venv/bin/activate       # Linux / macOS

# 2) Dependências (instala Django e Pillow)
pip install -r requirements.txt

# 3) Banco de dados
python manage.py migrate

# 4) Produtos de exemplo (com imagens)
python manage.py popular_produtos

# 5) Superusuário (acesso ao painel admin)
python manage.py createsuperuser

# 6) Servidor
python manage.py runserver
```

- Site: <http://127.0.0.1:8000/>
- Admin: <http://127.0.0.1:8000/admin/>

> No Linux/macOS use `python3` no lugar de `python` se necessário.

## Publicar no GitHub

```bash
git init
git add .
git commit -m "Primeira versão do site da padaria"
git branch -M main
git remote add origin https://github.com/SEU_USUARIO/padaria-django.git
git push -u origin main
```

Crie antes o repositório vazio em <https://github.com/new>. Se o terminal pedir senha, use um *Personal Access Token*
(GitHub → Settings → Developer settings → Personal access tokens) ou o GitHub Desktop.

## Publicar no PythonAnywhere (gratuito)

1. Crie uma conta *Beginner* em <https://www.pythonanywhere.com>.
2. Em **Consoles → Bash**:

```bash
git clone https://github.com/SEU_USUARIO/padaria-django.git
cd padaria-django
mkvirtualenv --python=/usr/bin/python3.10 venv
pip install -r requirements.txt
python manage.py migrate
python manage.py popular_produtos
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

(Se o Python 3.10 não existir na sua conta, use a versão mais recente listada, ex.: `python3.11`.)

3. Aba **Web → Add a new web app → Manual configuration** (mesma versão do Python).
4. **Virtualenv:** `/home/SEUUSUARIO/.virtualenvs/venv`
5. **Source code:** `/home/SEUUSUARIO/padaria-django`
6. Abra o **WSGI configuration file**, apague tudo e cole:

```python
import os
import sys

path = "/home/SEUUSUARIO/padaria-django"
if path not in sys.path:
    sys.path.append(path)

os.environ["DJANGO_SETTINGS_MODULE"] = "padaria.settings"

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

7. **Static files** (aba Web):

| URL | Directory |
|---|---|
| `/static/` | `/home/SEUUSUARIO/padaria-django/staticfiles` |
| `/media/` | `/home/SEUUSUARIO/padaria-django/media` |

8. Clique em **Reload** e acesse `https://SEUUSUARIO.pythonanywhere.com`.

Para atualizar depois: `cd padaria-django && git pull && python manage.py migrate && python manage.py collectstatic --noinput` e **Reload**.

Antes da entrega final, troque a `SECRET_KEY` e use `DEBUG = False` no servidor.

## Estrutura

```
padaria_projeto/
├── manage.py
├── requirements.txt
├── padaria/                 # configurações do projeto
└── produtos/                # aplicação principal
    ├── models.py            # Produto e Mensagem
    ├── views.py, urls.py, forms.py, carrinho.py, admin.py
    ├── migrations/0001_initial.py
    ├── management/commands/popular_produtos.py
    ├── seed_images/         # imagens dos produtos de exemplo
    ├── static/produtos/css/style.css
    └── templates/produtos/  # base, home, catálogo, detalhe, carrinho, sobre, contato
```

O relatório acadêmico (ABNT) está em `docs/`.
