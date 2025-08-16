from django.shortcuts import render
from .models import Produto
# Create your views here.

def lista_produtos(request):
    termo = request.GET.get('q','')
    qs = Produto.objects.all()

    if termo:
        qs = qs.filter(nome_icontains=termo)
        contexto = {
            'produtos': qs,
            'termo': termo
        }
        return render(request, 'catalogo/produtos_list.html', contexto)
