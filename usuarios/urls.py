from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('servicos/', views.servicos_view, name='servicos'),
    path('servicos/adicionar/', views.adicionar_servico, name='adicionar_servico'),
    path('servicos/alterar/', views.listar_servicos_view, name='listar_servicos'),
    path('servicos/alterar/<int:id>/', views.alterar_servico_view, name='alterar_servico'),
    path('servicos/excluir/<int:servico_id>/', views.excluir_servico, name='excluir_servico'),
    path('servicos/para_excluir/', views.excluir_servico, name='servicos_para_excluir'),
    path('servicos/pesquisar/', views.pesquisar_servico, name='pesquisar_servico'),
    path('relatorios/', views.relatorios, name='relatorios'),
    path('financeiro/', views.financeiro, name='financeiro'),
    path('financeiro/adicionar/', views.adicionar_financeiro, name='adicionar_financeiro'),
    path('financeiro/pesquisar/', views.pesquisar_financeiro, name='pesquisar_financeiro'),
    path('financeiro/alterar/<int:id>/', views.alterar_financeiro, name='alterar_financeiro'),
    path('financeiro/excluir/<int:id>/', views.excluir_financeiro, name='excluir_financeiro'),
    path('configuracoes/', views.configuracoes, name='configuracoes'),
    path('estoque/', views.listar_estoque, name='listar_estoque'),
    path('estoque/adicionar/', views.adicionar_produto, name='adicionar_produto'),
    path('estoque/remover/<int:produto_id>/', views.remover_produto, name='remover_produto'),
    path('estoque/atualizar_quantidade/<int:id>/', views.atualizar_quantidade, name='atualizar_quantidade'),
    path('estoque/alterar/<int:id>/', views.alterar_produto, name='alterar_produto'),

]
