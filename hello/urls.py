from django.urls import path
from . import views

app_name = 'hello'

urlpatterns = [
    path('', views.hello_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]

