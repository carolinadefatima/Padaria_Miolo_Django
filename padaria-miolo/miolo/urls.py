from django.contrib import admin
from django.urls import path

from loja import views

urlpatterns = [
    path("", views.cardapio, name="cardapio"),
    path("carrinho/", views.carrinho, name="carrinho"),
    path("carrinho/adicionar/<int:produto_id>/", views.adicionar, name="adicionar"),
    path("carrinho/remover/<int:produto_id>/", views.remover, name="remover"),
    path("pedido/confirmacao/", views.confirmacao, name="confirmacao"),
    path("admin/", admin.site.urls),
]
