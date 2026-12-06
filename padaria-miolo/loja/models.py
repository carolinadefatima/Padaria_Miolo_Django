from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class Produto(models.Model):
    class Categoria(models.TextChoices):
        PAES = "paes", "Pães"
        DOCES = "doces", "Doces"
        BEBIDAS = "bebidas", "Bebidas"

    nome = models.CharField(max_length=100)
    descricao = models.CharField(max_length=180)
    categoria = models.CharField(max_length=12, choices=Categoria.choices)
    preco = models.DecimalField(
        max_digits=8, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))]
    )
    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return self.nome


class Pedido(models.Model):
    class Modalidade(models.TextChoices):
        RETIRADA = "retirada", "Retirada no balcão"
        ENTREGA = "entrega", "Entrega em domicílio"

    class Status(models.TextChoices):
        RECEBIDO = "recebido", "Recebido"
        PREPARO = "preparo", "Em preparo"
        CONCLUIDO = "concluido", "Concluído"

    chave_checkout = models.UUIDField(unique=True, editable=False)
    nome = models.CharField("Seu nome", max_length=100)
    telefone = models.CharField(max_length=20)
    modalidade = models.CharField("Como quer receber?", max_length=10, choices=Modalidade.choices)
    endereco = models.CharField("Endereço de entrega", max_length=220, blank=True)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.RECEBIDO)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido #{self.pk}"


class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name="itens")
    produto = models.CharField(max_length=100)
    preco_unitario = models.DecimalField(max_digits=8, decimal_places=2)
    quantidade = models.PositiveSmallIntegerField()

    class Meta:
        verbose_name = "item do pedido"
        verbose_name_plural = "itens do pedido"
