from decimal import Decimal
from uuid import uuid4

from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import PedidoForm
from .models import ItemPedido, Pedido, Produto


def cardapio(request):
    return render(request, "loja/cardapio.html", {
        "produtos": Produto.objects.filter(disponivel=True).order_by("pk"),
        "contagem": sum(request.session.get("carrinho", {}).values()),
    })


def itens_do_carrinho(request):
    carrinho = request.session.get("carrinho", {})
    produtos = Produto.objects.filter(pk__in=carrinho.keys(), disponivel=True).order_by("pk")
    return [
        {"produto": produto, "quantidade": carrinho[str(produto.pk)],
         "subtotal": produto.preco * carrinho[str(produto.pk)]}
        for produto in produtos
    ]


@require_POST
def adicionar(request, produto_id):
    get_object_or_404(Produto, pk=produto_id, disponivel=True)
    carrinho = request.session.get("carrinho", {})
    chave = str(produto_id)
    carrinho[chave] = min(carrinho.get(chave, 0) + 1, 99)
    request.session["carrinho"] = carrinho
    request.session["chave_checkout"] = str(uuid4())
    if request.POST.get("origem") == "carrinho":
        return redirect("carrinho")
    return redirect("cardapio")


@require_POST
def remover(request, produto_id):
    carrinho = request.session.get("carrinho", {})
    chave = str(produto_id)
    if carrinho.get(chave, 0) > 1:
        carrinho[chave] -= 1
    else:
        carrinho.pop(chave, None)
    request.session["carrinho"] = carrinho
    request.session["chave_checkout"] = str(uuid4())
    return redirect("carrinho")


def carrinho(request):
    itens = itens_do_carrinho(request)
    total = sum((item["subtotal"] for item in itens), Decimal("0"))
    if itens and "chave_checkout" not in request.session:
        request.session["chave_checkout"] = str(uuid4())
    form = PedidoForm(request.POST if request.method == "POST" else None,
                      initial={"modalidade": Pedido.Modalidade.RETIRADA})
    if request.method == "POST" and itens and form.is_valid():
        chave = request.session["chave_checkout"]
        try:
            with transaction.atomic():
                pedido = form.save(commit=False)
                pedido.chave_checkout = chave
                pedido.total = total
                pedido.save()
                ItemPedido.objects.bulk_create([
                    ItemPedido(pedido=pedido, produto=item["produto"].nome,
                               quantidade=item["quantidade"], preco_unitario=item["produto"].preco)
                    for item in itens
                ])
        except IntegrityError:
            pedido = Pedido.objects.filter(chave_checkout=chave).first()
            if pedido is None:
                raise
        request.session["carrinho"] = {}
        request.session.pop("chave_checkout", None)
        request.session["ultimo_pedido"] = pedido.pk
        return redirect("confirmacao")
    return render(request, "loja/carrinho.html", {"itens": itens, "total": total, "form": form})


def confirmacao(request):
    pedido_id = request.session.get("ultimo_pedido")
    if pedido_id is None:
        return redirect("cardapio")
    pedido = get_object_or_404(Pedido, pk=pedido_id)
    return render(request, "loja/confirmacao.html", {"pedido": pedido})
