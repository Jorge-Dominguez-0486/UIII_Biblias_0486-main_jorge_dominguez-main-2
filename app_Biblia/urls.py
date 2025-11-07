from django.urls import path
from . import views

urlpatterns = [

    # ========= INICIO =========
    path("", views.inicio, name="inicio"),


    # ==========================
    # ======== CLIENTE =========
    # ==========================
    path("agregar_cliente/", views.agregar_cliente, name="agregar_cliente"),
    path("ver_cliente/", views.ver_cliente, name="ver_cliente"),
    path("actualizar_cliente/<int:id>/", views.actualizar_cliente, name="actualizar_cliente"),
    path("realizar_actualizacion_cliente/<int:id>/", views.realizar_actualizacion_cliente, name="realizar_actualizacion_cliente"),
    path("borrar_cliente/<int:id>/", views.borrar_cliente, name="borrar_cliente"),


    # ==========================
    # ========= PEDIDO =========
    # ==========================
    path("agregar_pedido/", views.agregar_pedido, name="agregar_pedido"),
    path("ver_pedido/", views.ver_pedido, name="ver_pedido"),
    path("actualizar_pedido/<int:id>/", views.actualizar_pedido, name="actualizar_pedido"),
    path("realizar_actualizacion_pedido/<int:id>/", views.realizar_actualizacion_pedido, name="realizar_actualizacion_pedido"),
    path("borrar_pedido/<int:id>/", views.borrar_pedido, name="borrar_pedido"),
]
