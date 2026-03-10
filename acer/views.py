from django.shortcuts import render
from .models import Kino

def home_page(request):
    kinolar = Kino.objects.all()
    return render(request, 'home.html', {'kinolar': kinolar})

def kinolar_detail(request, pk):
    kino = Kino.objects.get(pk=pk)
    return render(request, 'detail.html', {'kino': kino})