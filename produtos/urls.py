from django.urls import path

from . import views

app_name = "produtos"

urlpatterns = [
    path("", views.home, name="home"),
    path("produtos/", views.catalogo, name="catalogo"),
    path("produtos/<int:pk>/", views.detalhe, name="detalhe"),
    path("carrinho/", views.carrinho, name="carrinho"),
    path("carrinho/adicionar/<int:pk>/", views.adicionar, name="adicionar"),
    path("carrinho/atualizar/<int:pk>/", views.atualizar, name="atualizar"),
    path("carrinho/remover/<int:pk>/", views.remover, name="remover"),
    path("carrinho/limpar/", views.limpar, name="limpar"),
    path("carrinho/finalizar/", views.finalizar, name="finalizar"),
    path("sobre/", views.sobre, name="sobre"),
    path("contato/", views.contato, name="contato"),
]
