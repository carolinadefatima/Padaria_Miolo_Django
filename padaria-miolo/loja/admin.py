from django.contrib import admin

from .models import ItemPedido, Pedido, Produto

admin.site.site_header = "Padaria Miolo · Administração"


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("nome", "categoria", "preco", "disponivel")
    list_filter = ("categoria", "disponivel")


class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    fields = ("produto", "quantidade", "preco_unitario")
    readonly_fields = fields
    extra = 0
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "modalidade", "status", "total", "criado_em")
    list_filter = ("modalidade", "status")
    readonly_fields = ("nome", "telefone", "modalidade", "endereco", "total", "criado_em")
    inlines = [ItemPedidoInline]

    def has_add_permission(self, request):
        return False
