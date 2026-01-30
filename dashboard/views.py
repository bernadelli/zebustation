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

@login_required
def temperatura_api(request):
    leituras = Temperatura.objects.order_by('-timestamp')[:20]
    ultima = leituras.first()

    historico = [
        {
            "hora": l.timestamp.strftime("%H:%M:%S"),
            "valor": l.valor
        }
        for l in reversed(leituras)
    ]

    if not ultima:
        return JsonResponse({
            "temperatura_atual": None,
            "status": "Indefinido",
            "historico": []
        })

    status = "Normal" if ultima.valor < 60 else "Alerta"

    return JsonResponse({
        "temperatura_atual": ultima.valor,
        "status": status,
        "historico": historico
    })

@login_required
def tensao_api(request):
    leituras = Tensao.objects.order_by('-timestamp')[:20]
    ultima = leituras.first()

    historico = [
        {
            "hora": l.timestamp.strftime("%H:%M:%S"),
            "valor": l.valor
        }
        for l in reversed(leituras)
    ]

    if not ultima:
        return JsonResponse({
            "valor": None,
            "status": "Indefinido",
            "historico": []
        })

    valor = ultima.valor

    if valor >= 3.2:
        status = "Normal"
    elif valor >= 3.0:
        status = "Alerta"
    else:
        status = "Crítico"

    return JsonResponse({
        "valor": valor,
        "status": status,
        "historico": historico
    })
