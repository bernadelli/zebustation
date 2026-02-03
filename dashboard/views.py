from django.shortcuts import render
from django.http import JsonResponse
from dashboard.decorators import login_required
from dashboard.models import Temperatura, Tensao


# =========================
# PÁGINAS
# =========================

@login_required
def home(request):
    return render(request, "dashboard/home.html")


@login_required
def temperatura(request):
    return render(request, "dashboard/temperatura.html")


@login_required
def tensao(request):
    return render(request, "dashboard/tensao.html")


# =========================
# API – TEMPERATURA
# =========================

@login_required
def temperatura_api(request):
    leituras = Temperatura.objects.order_by("-timestamp")[:20]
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


# =========================
# API – TENSÃO
# =========================

@login_required
def tensao_api(request):
    leituras = Tensao.objects.order_by("-timestamp")[:20]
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
            "tensao_atual": None,
            "status": "Indefinido",
            "historico": []
        })

    v = ultima.valor
    if v >= 3.2:
        status = "Normal"
    elif v >= 3.0:
        status = "Alerta"
    else:
        status = "Crítico"

    return JsonResponse({
        "tensao_atual": v,
        "status": status,
        "historico": historico
    })


# =========================
# API – DASHBOARD (RESUMO)
# =========================

@login_required
def telemetria_api(request):
    temp = Temperatura.objects.order_by("-timestamp").first()
    tensao = Tensao.objects.order_by("-timestamp").first()

    return JsonResponse({
        "temperatura": {
            "valor": temp.valor if temp else None,
            "status": "Normal" if temp and temp.valor < 60 else "Alerta" if temp else "Indefinido"
        },
        "tensao": {
            "valor": tensao.valor if tensao else None,
            "status": (
                "Normal" if tensao and tensao.valor >= 3.2 else
                "Alerta" if tensao and tensao.valor >= 3.0 else
                "Crítico" if tensao else "Indefinido"
            )
        }
    })
