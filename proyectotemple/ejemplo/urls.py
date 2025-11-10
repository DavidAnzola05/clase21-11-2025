from django.urls import path
from . import views

urlpatterns = [
    # Rutas de API
    path('api/productos/', views.listar_productos_api),  # Para listar productos (API)
    path('api/productos/agregar/', views.agregar_producto_api),  # Para agregar producto (API)
    path('api/productos/modificar/<int:id_producto>/', views.modificar_producto_api),  # Para modificar producto (API)
    path('api/productos/eliminar/<int:id_producto>/', views.eliminar_producto_api),  # Para eliminar producto (API)
    
    # Rutas para la interfaz HTML
    path('listar/', views.listar_productos, name='listar_productos'),  # Para listar productos (HTML)
    path('agregar/', views.agregar_producto, name='agregar_producto'),  # Para agregar producto (HTML)
    path('modificar/<int:id_producto>/', views.modificar_producto, name='modificar_producto'),  # Para modificar producto (HTML)
    path('eliminar/<int:id_producto>/', views.eliminar_producto, name='eliminar_producto'),  # Para eliminar producto (HTML)
]
