from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Servico, Financeiro, Configuracao, Produto
from .forms import ServicoForm, FinanceiroForm
from django.contrib import messages
from django.db.models import Sum
from django.utils import timezone
from datetime import datetime, timedelta
from .models import Configuracao
from .forms import ProdutoForm



# Página de login
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home') 
            else:
                form.add_error(None, "Usuário ou senha inválidos.")
                return render(request, 'registration/login.html', {'form': form})
        else:
            return render(request, 'registration/login.html', {'form': form})
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})


# Redirecionamento para o dashboard
@login_required
def dashboard(request):
    return redirect('login')

@login_required
def home_view(request):
    return render(request, 'home.html')

@login_required
def servicos_view(request):
    servicos = Servico.objects.all()
    return render(request, 'servicos.html', {'servicos': servicos})

@login_required
def listar_servicos_view(request):
    servicos = Servico.objects.all()
    return render(request, 'listar_servicos.html', {'servicos': servicos})

@login_required
def adicionar_servico(request):
    if request.method == 'POST':
        form = ServicoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Serviço adicionado com sucesso!")
            return redirect('servicos')
    else:
        form = ServicoForm()
    return render(request, 'adicionar_servico.html', {'form': form})

@login_required
def alterar_servico_view(request, id):
    servico = get_object_or_404(Servico, id=id)
    if request.method == 'POST':
        form = ServicoForm(request.POST, instance=servico)
        if form.is_valid():
            form.save()
            messages.success(request, "Serviço alterado com sucesso!")
            return redirect('servicos')
    else:
        form = ServicoForm(instance=servico)
    return render(request, 'alterar_servico.html', {'form': form})

@login_required
def excluir_servico(request, servico_id):
    servico = get_object_or_404(Servico, id=servico_id)
    
    if request.method == "POST":
        servico.delete()
        return redirect('servicos') 


@login_required
def pesquisar_servico(request):
    query = request.GET.get('q', '')
    servicos = Servico.objects.filter(nome__icontains=query)
    return render(request, 'servicos.html', {'servicos': servicos})


# RELATÓRIOS
@login_required
def relatorios(request):
    hoje = timezone.now().date()
    trinta_dias_atras = hoje - timedelta(days=30)

    data_inicio = request.GET.get('data_inicio')
    data_fim = request.GET.get('data_fim')

    if data_inicio and data_fim:
        try:
            data_inicio = datetime.strptime(data_inicio, '%Y-%m-%d').date()
            data_fim = datetime.strptime(data_fim, '%Y-%m-%d').date()
        except ValueError:
            data_inicio = trinta_dias_atras
            data_fim = hoje
    else:
        data_inicio = trinta_dias_atras
        data_fim = hoje

    # SERVIÇOS
    servicos = Servico.objects.filter(data__range=(data_inicio, data_fim))
    total_servicos = servicos.count()
    total_valor_servicos = servicos.aggregate(Sum('valor'))['valor__sum'] or 0

    # FINANCEIRO
    entradas = Financeiro.objects.filter(tipo='entrada', data__range=(data_inicio, data_fim))
    total_valor_entradas = entradas.aggregate(Sum('valor'))['valor__sum'] or 0

    saidas = Financeiro.objects.filter(tipo='saida', data__range=(data_inicio, data_fim))
    total_saidas = saidas.aggregate(Sum('valor'))['valor__sum'] or 0

    # TOTAL ENTRADAS = valor de serviços + entradas do financeiro
    total_entradas = total_valor_servicos + total_valor_entradas

    # LUCRO / PREJUÍZO
    resultado = total_entradas - total_saidas

    # SERVIÇOS ÚLTIMOS 30 DIAS
    total_servicos_30_dias = Servico.objects.filter(data__range=(trinta_dias_atras, hoje)).count()

    contexto = {
        'total_servicos': total_servicos,
        'total_valor_servicos': total_valor_servicos,
        'total_servicos_30_dias': total_servicos_30_dias,
        'total_entradas': total_entradas,
        'total_saidas': total_saidas,
        'resultado': resultado,
        'data_inicio': data_inicio,
        'data_fim': data_fim,
    }

    return render(request, 'relatorios.html', contexto)




# FINANCEIRO
@login_required
def financeiro(request):
    registros = Financeiro.objects.all().order_by('-data') 

    contexto = {
        'registros': registros,
    }
    return render(request, 'financeiro.html', contexto)

@login_required
def adicionar_financeiro(request):
    if request.method == 'POST':
        form = FinanceiroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('financeiro')
    else:
        form = FinanceiroForm()
    
    return render(request, 'adicionar_financeiro.html', {'form': form})

@login_required
def pesquisar_financeiro(request):
    query = request.GET.get('q', '')
    resultados = Financeiro.objects.filter(descricao__icontains=query)
    contexto = {
        'resultados': resultados,
        'query': query,
    }
    return render(request, 'financeiro_pesquisar.html', contexto)


@login_required
def alterar_financeiro(request, id):
    registro = get_object_or_404(Financeiro, id=id)

    if request.method == 'POST':
        form = FinanceiroForm(request.POST, instance=registro)
        if form.is_valid():
            form.save()
            return redirect('financeiro')
    else:
        form = FinanceiroForm(instance=registro)

    return render(request, 'alterar_financeiro.html', {'form': form, 'registro': registro})

@login_required
def excluir_financeiro(request, id):
    financeiro = get_object_or_404(Financeiro, pk=id)
    financeiro.delete()
    return redirect('financeiro')


@login_required
def configuracoes(request):
    config, _ = Configuracao.objects.get_or_create(id=1)

    if request.method == 'POST':
        config.nome = request.POST.get('nome')
        config.telefone = request.POST.get('telefone')
        config.email = request.POST.get('email')
        config.endereco = request.POST.get('endereco')
        config.horario_funcionamento = request.POST.get('horario_funcionamento')
        config.cnpj = request.POST.get('cnpj')
        config.save()
        return redirect('configuracoes')

    return render(request, 'configuracoes.html', {'config': config})


#ESTOQUE
@login_required
def listar_estoque(request):
    produtos = Produto.objects.all()
    return render(request, 'listar.html', {'produtos': produtos})

@login_required
def adicionar_produto(request):
    if request.method == 'POST':
        codigo = request.POST.get('codigo')
        nome = request.POST.get('nome')
        descricao = request.POST.get('descricao')
        preco_custo = request.POST.get('preco_custo')
        preco_venda = request.POST.get('preco_venda')
        quantidade = request.POST.get('quantidade')

        Produto.objects.create(
            codigo=codigo,
            nome=nome,
            descricao=descricao,
            preco_custo=preco_custo,
            preco_venda=preco_venda,
            quantidade=quantidade
        )
        return redirect('listar_estoque')

    return render(request, 'adicionar.html')

@login_required
def remover_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    if request.method == 'POST':
        produto.delete()
        return redirect('listar_estoque')
    return render(request, 'remover.html', {'produto': produto})

@login_required
def atualizar_quantidade(request, id):
    if request.method == 'POST':
        nova_qtd = request.POST.get('nova_quantidade')
        produto = get_object_or_404(Produto, id=id)

        try:
            nova_qtd = int(nova_qtd)
            if nova_qtd >= 0:
                produto.quantidade = nova_qtd
                produto.save()
            else:
                messages.error(request, 'A quantidade não pode ser negativa.')
        except ValueError:
            messages.error(request, 'Valor inválido para quantidade.')

    return redirect('listar_estoque')

@login_required
def alterar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)

    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            form.save()
            return redirect('listar_estoque')
    else:
        form = ProdutoForm(instance=produto)

    return render(request, 'alterar_produto.html', {'form': form, 'produto': produto})