from django.shortcuts import render
from datetime import datetime

def index(request):
    # Obtenim la data i hora actuals
    ara = datetime.now()
    context = {
        'titol': "Exercici 11",
        'missatge': "Desplegament i control de versions amb Django",
        'data': ara.strftime("%d/%m/%Y"),
        'hora': ara.strftime("%H:%M")
    }
    return render(request, 'index.html', context)
