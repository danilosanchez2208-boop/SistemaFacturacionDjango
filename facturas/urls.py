from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    # Clientes
    path('clientes/', views.lista_clientes, name='clientes'),
    path('clientes/nuevo/', views.nuevo_cliente, name='nuevo_cliente'),
    path('clientes/editar/<int:id>/', views.editar_cliente, name='editar_cliente'),
    path('clientes/eliminar/<int:id>/', views.eliminar_cliente, name='eliminar_cliente'),

    # Productos
    path('productos/', views.lista_productos, name='productos'),
    path('productos/nuevo/', views.nuevo_producto, name='nuevo_producto'),
    path('productos/editar/<int:id>/', views.editar_producto, name='editar_producto'),
    path('productos/eliminar/<int:id>/', views.eliminar_producto, name='eliminar_producto'),

    # Facturas
    path('facturas/', views.lista_facturas, name='facturas'),
    path('facturas/nueva/', views.nueva_factura, name='nueva_factura'),

    # NUEVA RUTA
    path('facturas/<int:id>/', views.detalle_factura, name='detalle_factura'),
]