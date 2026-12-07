from decimal import Decimal

from .models import Produto


class Carrinho:
    """Carrinho de compras simples, guardado na sessão do visitante."""

    CHAVE = "carrinho"

    def __init__(self, request):
        self.session = request.session
        self.itens = self.session.setdefault(self.CHAVE, {})

    def _salvar(self):
        self.session.modified = True

    def adicionar(self, produto, quantidade=1):
        """Soma a quantidade respeitando o estoque. Retorna True se adicionou algo."""
        pid = str(produto.pk)
        atual = self.itens.get(pid, 0)
        nova = min(atual + quantidade, produto.estoque)
        if nova <= 0 or nova == atual:
            return False
        self.itens[pid] = nova
        self._salvar()
        return True

    def definir(self, produto, quantidade):
        """Define a quantidade exata (0 ou menos remove o item)."""
        if quantidade <= 0:
            self.remover(produto)
            return
        self.itens[str(produto.pk)] = min(quantidade, produto.estoque)
        self._salvar()

    def remover(self, produto):
        self.itens.pop(str(produto.pk), None)
        self._salvar()

    def limpar(self):
        self.session[self.CHAVE] = {}
        self.itens = self.session[self.CHAVE]
        self._salvar()

    def lista(self):
        """Retorna uma lista de dicts com produto, quantidade e subtotal."""
        produtos = Produto.objects.in_bulk([int(pid) for pid in self.itens])
        resultado = []
        for pid, quantidade in self.itens.items():
            produto = produtos.get(int(pid))
            if produto:
                resultado.append(
                    {
                        "produto": produto,
                        "quantidade": quantidade,
                        "subtotal": produto.preco * quantidade,
                    }
                )
        return resultado

    def total(self, itens=None):
        itens = itens if itens is not None else self.lista()
        return sum((i["subtotal"] for i in itens), Decimal("0.00"))

    def quantidade_total(self):
        return sum(self.itens.values())
