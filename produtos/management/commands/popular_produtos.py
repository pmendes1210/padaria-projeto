from decimal import Decimal
from pathlib import Path

from django.core.files import File
from django.core.management.base import BaseCommand

from produtos.models import Produto

PASTA_IMAGENS = Path(__file__).resolve().parents[2] / "seed_images"

DADOS = [
    {
        "nome": "Pão Francês",
        "descricao": "O clássico crocante por fora e macio por dentro, assado várias vezes ao dia. Vendido por unidade.",
        "preco": Decimal("0.80"),
        "estoque": 200,
        "arquivo": "pao-frances.png",
    },
    {
        "nome": "Pão Integral",
        "descricao": "Feito com farinha integral e sementes, rico em fibras. Ideal para um café da manhã equilibrado.",
        "preco": Decimal("1.50"),
        "estoque": 80,
        "arquivo": "pao-integral.png",
    },
    {
        "nome": "Croissant",
        "descricao": "Massa folhada amanteigada, leve e dourada. Perfeito para acompanhar um café.",
        "preco": Decimal("6.50"),
        "estoque": 40,
        "arquivo": "croissant.png",
    },
    {
        "nome": "Sonho",
        "descricao": "Massa fofinha recheada com creme de baunilha e polvilhada com açúcar.",
        "preco": Decimal("5.00"),
        "estoque": 30,
        "arquivo": "sonho.png",
    },
    {
        "nome": "Bolo de Chocolate",
        "descricao": "Bolo úmido de chocolate com cobertura cremosa. Fatia generosa para adoçar o seu dia.",
        "preco": Decimal("9.90"),
        "estoque": 25,
        "arquivo": "bolo-de-chocolate.png",
    },
    {
        "nome": "Café Expresso",
        "descricao": "Café 100% arábica, encorpado e aromático, preparado na hora.",
        "preco": Decimal("4.50"),
        "estoque": 100,
        "arquivo": "cafe-expresso.png",
    },
]


class Command(BaseCommand):
    help = "Cadastra os produtos de exemplo da padaria (com imagens ilustrativas)."

    def handle(self, *args, **options):
        for dados in DADOS:
            dados = dict(dados)
            arquivo = dados.pop("arquivo")
            produto, criado = Produto.objects.update_or_create(
                nome=dados["nome"], defaults=dados
            )

            caminho = PASTA_IMAGENS / arquivo
            if not produto.imagem and caminho.exists():
                with caminho.open("rb") as f:
                    produto.imagem.save(arquivo, File(f), save=True)

            acao = "criado" if criado else "atualizado"
            self.stdout.write(f"Produto {acao}: {produto.nome}")
        self.stdout.write(self.style.SUCCESS("Dados de exemplo carregados."))
