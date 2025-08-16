from django.contrib import admin
from .models import Produto
# Register your models here.

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome','preco','estoque','data_cadastro')
    list_filter = ('data_cadastro',)
    search_fields = ('nome','descricao')