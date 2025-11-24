# home/views.py
from django.shortcuts import render

def index(request):
    # Renderiza el template home/index.html
    return render(request, 'home/index.html')