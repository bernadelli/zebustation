from django.urls import path
from . import views

app_name = 'cadastro'

urlpatterns = [
    path('', views.criar_usuario, name='criar_usuario'),
    path('listar/', views.listar_usuario, name='listar_usuario'),
    path('editar/<int:id>/', views.editar_usuario, name='editar_usuario'),
    path('excluir/<int:id>/', views.excluir_usuario, name='excluir_usuario'),
]
