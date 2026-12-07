from django import forms

from .models import Mensagem


class ContatoForm(forms.ModelForm):
    class Meta:
        model = Mensagem
        fields = ["nome", "email", "assunto", "mensagem"]
        widgets = {
            "nome": forms.TextInput(attrs={"class": "form-control", "placeholder": "Seu nome"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "voce@email.com"}),
            "assunto": forms.TextInput(attrs={"class": "form-control", "placeholder": "Sobre o que deseja falar?"}),
            "mensagem": forms.Textarea(attrs={"class": "form-control", "rows": 5, "placeholder": "Escreva sua mensagem"}),
        }
