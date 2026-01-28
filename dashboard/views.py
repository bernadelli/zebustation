from django.shortcuts import render
from django.http import JsonResponse
from dashboard.decorators import login_required
from dashboard.models import Temperatura, Tensao


@login_required
def home(request):
    return render(request, 'dashboard/home.html')


@login_required
def temperatura(request):
    return render(request, 'dashboard/temperatura.html')


@login_required
def tensao(request):
    return render(request, 'dashboard/tensao.html')


@login_required
def telemetria_api(request):
    # Última temperatura
    temp = Temperatura.objects.order_by('-timestamp').first()
    tensao = Tensao.objects.order_by('-timestamp').first()

    # --- Temperatura ---
    if temp:
        temp_valor = temp.valor
        temp_status = "Normal" if temp.valor < 60 else "Alerta"
        timestamp = temp.timestamp
    else:
        temp_valor = None
        temp_status = "Indefinido"
        timestamp = None

    # --- Tensão ---
    if tensao:
        v = tensao.valor
        if v >= 3.2:
            tensao_status = "Normal"
        elif v >= 3.0:
            tensao_status = "Alerta"
        else:
            tensao_status = "Crítico"
        tensao_valor = v
        timestamp = tensao.timestamp if not timestamp else max(timestamp, tensao.timestamp)
    else:
        tensao_valor = None
        tensao_status = "Indefinido"

    data = {
        "timestamp": timestamp.strftime("%H:%M:%S") if timestamp else "--",

        "temperatura": {
            "valor": temp_valor,
            "status": temp_status
        },

        "tensao": {
            "valor": tensao_valor,
            "status": tensao_status
        }
    }

    return JsonResponse(data)

