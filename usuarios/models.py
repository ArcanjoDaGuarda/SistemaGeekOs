from django.db import models

class Servico(models.Model):
    nome = models.CharField(max_length=100) 
    data = models.DateField() 
    valor = models.DecimalField(max_digits=10, decimal_places=2) 
    descricao = models.TextField()

    def __str__(self):
        return self.nome
    

class Financeiro(models.Model):
    TIPO_CHOICES = [
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
    ]

    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    descricao = models.TextField(blank=True, null=True)
    data = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_tipo_display()} - R$ {self.valor:.2f} em {self.data}"
    
from django.db import models

class Configuracao(models.Model):
    nome = models.CharField(max_length=100, blank=True, null=True)
    telefone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    endereco = models.CharField(max_length=255, blank=True, null=True)
    horario_funcionamento = models.CharField(max_length=100, blank=True, null=True)
    cnpj = models.CharField(max_length=18, blank=True, null=True)

    def __str__(self):
        return self.nome or "Configuração da Loja"


class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    preco_custo = models.DecimalField(max_digits=10, decimal_places=2)
    preco_venda = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade = models.IntegerField()
    codigo = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nome