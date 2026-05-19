from django import forms
from .models import Servico, Financeiro, Produto

class ServicoForm(forms.ModelForm):
    class Meta:
        model = Servico
        fields = ['nome', 'data', 'valor', 'descricao'] 


class FinanceiroForm(forms.ModelForm):
    class Meta:
        model = Financeiro
        fields = ['tipo', 'valor', 'descricao'] 
        widgets = {
            'valor': forms.NumberInput(attrs={'step': '0.01'}),
        }

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'descricao', 'preco_custo', 'preco_venda', 'quantidade']