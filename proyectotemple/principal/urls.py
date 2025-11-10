# mi_backend/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('ejemplo/', include('ejemplo.urls')),  # Incluye las URLs de la app `ejemplo`
]
