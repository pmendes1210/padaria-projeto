from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse


class Produto(models.Model):
    nome = models.CharField("Nome", max_length=100)
    descricao = models.TextField("Descrição")
    preco = models.DecimalField(
        "Preço (R$)",
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    imagem = models.ImageField(
        "Imagem", upload_to="produtos/", blank=True, null=True
    )
    estoque = models.PositiveIntegerField("Estoque", default=0)
    criado_em = models.DateTimeField("Cadastrado em", auto_now_add=True)

    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ["nome"]

    def __str__(self):
        return self.nome

    @property
    def disponivel(self):
        return self.estoque > 0

    def get_absolute_url(self):
        return reverse("produtos:detalhe", args=[self.pk])


class Mensagem(models.Model):
    """Mensagens enviadas pela página de contato."""

    nome = models.CharField("Nome", max_length=100)
    email = models.EmailField("E-mail")
    assunto = models.CharField("Assunto", max_length=150)
    mensagem = models.TextField("Mensagem")
    criado_em = models.DateTimeField("Enviada em", auto_now_add=True)

    class Meta:
        verbose_name = "Mensagem de contato"
        verbose_name_plural = "Mensagens de contato"
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.assunto} - {self.nome}"
