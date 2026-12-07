import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Mensagem",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nome", models.CharField(max_length=100, verbose_name="Nome")),
                ("email", models.EmailField(max_length=254, verbose_name="E-mail")),
                ("assunto", models.CharField(max_length=150, verbose_name="Assunto")),
                ("mensagem", models.TextField(verbose_name="Mensagem")),
                ("criado_em", models.DateTimeField(auto_now_add=True, verbose_name="Enviada em")),
            ],
            options={
                "verbose_name": "Mensagem de contato",
                "verbose_name_plural": "Mensagens de contato",
                "ordering": ["-criado_em"],
            },
        ),
        migrations.CreateModel(
            name="Produto",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nome", models.CharField(max_length=100, verbose_name="Nome")),
                ("descricao", models.TextField(verbose_name="Descrição")),
                (
                    "preco",
                    models.DecimalField(
                        decimal_places=2,
                        max_digits=8,
                        validators=[django.core.validators.MinValueValidator(0)],
                        verbose_name="Preço (R$)",
                    ),
                ),
                (
                    "imagem",
                    models.ImageField(blank=True, null=True, upload_to="produtos/", verbose_name="Imagem"),
                ),
                ("estoque", models.PositiveIntegerField(default=0, verbose_name="Estoque")),
                ("criado_em", models.DateTimeField(auto_now_add=True, verbose_name="Cadastrado em")),
            ],
            options={
                "verbose_name": "Produto",
                "verbose_name_plural": "Produtos",
                "ordering": ["nome"],
            },
        ),
    ]
