from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('hello.urls')),        # login em /
    path('dashboard/', include('dashboard.urls')),
    path('cadastro/', include('cadastro.urls')),
]

