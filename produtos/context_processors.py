from .carrinho import Carrinho


def carrinho(request):
    """Disponibiliza a quantidade de itens do carrinho em todos os templates."""
    return {"carrinho_quantidade": Carrinho(request).quantidade_total()}
