from django.urls import path
from . import views

app_name = "dashboard"

urlpatterns = [
    # Página principal
    path("", views.home, name="home"),

    # Páginas individuais
    path("temperatura/", views.temperatura, name="temperatura"),
    path("tensao/", views.tensao, name="tensao"),

    # APIs
    path("api/telemetria/", views.telemetria_api, name="telemetria_api"),
    path("api/temperatura/", views.temperatura_api, name="temperatura_api"),
    path("api/tensao/", views.tensao_api, name="tensao_api"),
]

