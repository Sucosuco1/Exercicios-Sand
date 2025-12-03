from django.contrib import admin
from .models import Pessoa

@admin.register(Pessoa)
class PessoaAdmin(admin.ModelAdmin):
    # Colunas que aparecem na lista
    list_display = ('nome', 'email', 'telefone', 'bairro', 'data_nascimento')
    # Campos que permitem pesquisa
    search_fields = ('nome', 'cpf', 'email')
    # Filtro lateral
    list_filter = ('bairro',)