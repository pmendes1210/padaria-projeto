from django.contrib import messages
from django.db import transaction
from django.db.models import F, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .carrinho import Carrinho
from .forms import ContatoForm
from .models import Produto


def _inteiro(valor, padrao=1):
    try:
        return int(valor)
    except (TypeError, ValueError):
        return padrao


def _destino_seguro(request):
    """Retorna o parâmetro 'next' apenas se for um endereço do próprio site."""
    destino = request.POST.get("next", "")
    if destino and url_has_allowed_host_and_scheme(
        destino, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    ):
        return destino
    return ""


def home(request):
    destaques = Produto.objects.filter(estoque__gt=0).order_by("-criado_em", "nome")[:4]
    return render(request, "produtos/home.html", {"destaques": destaques})


def catalogo(request):
    busca = request.GET.get("q", "").strip()
    produtos = Produto.objects.all()
    if busca:
        produtos = produtos.filter(
            Q(nome__icontains=busca) | Q(descricao__icontains=busca)
        )
    return render(
        request, "produtos/catalogo.html", {"produtos": produtos, "busca": busca}
    )


def detalhe(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    return render(request, "produtos/detalhe.html", {"produto": produto})


@require_POST
def adicionar(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    quantidade = max(_inteiro(request.POST.get("quantidade"), 1), 1)
    cesta = Carrinho(request)

    if produto.estoque == 0:
        messages.error(request, f"{produto.nome} está esgotado no momento.")
    elif cesta.adicionar(produto, quantidade):
        messages.success(request, f"{produto.nome} foi adicionado ao carrinho.")
    else:
        messages.warning(
            request,
            f"Você já tem todo o estoque disponível de {produto.nome} no carrinho.",
        )

    return redirect(_destino_seguro(request) or "produtos:carrinho")


def carrinho(request):
    cesta = Carrinho(request)
    itens = cesta.lista()
    return render(
        request,
        "produtos/carrinho.html",
        {"itens": itens, "total": cesta.total(itens)},
    )


@require_POST
def atualizar(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    quantidade = _inteiro(request.POST.get("quantidade"), 1)
    Carrinho(request).definir(produto, quantidade)
    messages.success(request, "Carrinho atualizado.")
    return redirect("produtos:carrinho")


@require_POST
def remover(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    Carrinho(request).remover(produto)
    messages.success(request, f"{produto.nome} foi removido do carrinho.")
    return redirect("produtos:carrinho")


@require_POST
def limpar(request):
    Carrinho(request).limpar()
    messages.success(request, "Seu carrinho foi esvaziado.")
    return redirect("produtos:carrinho")


@require_POST
def finalizar(request):
    cesta = Carrinho(request)
    itens = cesta.lista()
    nome = request.POST.get("nome", "").strip()

    if not itens:
        messages.warning(request, "Seu carrinho está vazio.")
        return redirect("produtos:catalogo")
    if not nome:
        messages.error(request, "Informe seu nome para a retirada do pedido.")
        return redirect("produtos:carrinho")

    # Confere o estoque e dá baixa na mesma transação
    with transaction.atomic():
        for item in itens:
            atual = Produto.objects.get(pk=item["produto"].pk)
            if atual.estoque < item["quantidade"]:
                messages.error(
                    request,
                    f"Estoque insuficiente de {atual.nome} (restam {atual.estoque}). "
                    "Ajuste a quantidade e tente novamente.",
                )
                return redirect("produtos:carrinho")
        for item in itens:
            Produto.objects.filter(pk=item["produto"].pk).update(
                estoque=F("estoque") - item["quantidade"]
            )

    total = cesta.total(itens)
    numero = timezone.localtime().strftime("%d%m-%H%M%S")
    cesta.limpar()

    return render(
        request,
        "produtos/pedido_concluido.html",
        {"itens": itens, "total": total, "nome": nome, "numero": numero},
    )


def sobre(request):
    return render(request, "produtos/sobre.html")


def contato(request):
    if request.method == "POST":
        form = ContatoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request, "Mensagem enviada com sucesso! Responderemos em breve."
            )
            return redirect("produtos:contato")
    else:
        form = ContatoForm()
    return render(request, "produtos/contato.html", {"form": form})
