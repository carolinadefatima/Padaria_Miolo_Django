from django import forms

from .models import Pedido


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ["nome", "telefone", "modalidade", "endereco"]
        widgets = {
            "nome": forms.TextInput(attrs={"autocomplete": "name", "placeholder": "Seu nome completo"}),
            "telefone": forms.TextInput(attrs={"type": "tel", "autocomplete": "tel", "placeholder": "(61) 99999-9999"}),
            "endereco": forms.TextInput(attrs={"autocomplete": "street-address", "placeholder": "Rua, número, bairro e complemento"}),
        }
        labels = {"telefone": "Telefone"}

    def clean(self):
        dados = super().clean()
        if dados.get("modalidade") == Pedido.Modalidade.ENTREGA and not dados.get("endereco"):
            self.add_error("endereco", "Informe o endereço para receber seu pedido.")
        if dados.get("modalidade") == Pedido.Modalidade.RETIRADA:
            dados["endereco"] = ""
        return dados
