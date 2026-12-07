from django.contrib import admin

from .models import Mensagem, Produto


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("nome", "preco", "estoque", "criado_em")
    list_editable = ("preco", "estoque")
    search_fields = ("nome", "descricao")
    list_filter = ("criado_em",)
    ordering = ("nome",)


@admin.register(Mensagem)
class MensagemAdmin(admin.ModelAdmin):
    list_display = ("assunto", "nome", "email", "criado_em")
    search_fields = ("nome", "email", "assunto", "mensagem")
    readonly_fields = ("criado_em",)
