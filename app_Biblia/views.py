from django.shortcuts import render, redirect, get_object_or_404
from .models import ClienteGlobal, Pedido


# =============================
# ======== CLIENTE ============
# =============================

def inicio(request):
    return render(request, "inicio.html")


# CREATE
def agregar_cliente(request):
    if request.method == "POST":
        ClienteGlobal.objects.create(
            nombre=request.POST["nombre"],
            apellido=request.POST["apellido"],
            telefono=request.POST["telefono"],
            correo=request.POST["correo"],
            direccion=request.POST["direccion"],
        )
        return redirect("ver_cliente")
    return render(request, "cliente/agregar_cliente.html")


# READ
def ver_cliente(request):
    clientes = ClienteGlobal.objects.all()
    return render(request, "cliente/ver_cliente.html", {"clientes": clientes})


# GET → presentación
def actualizar_cliente(request, id):
    cliente = get_object_or_404(ClienteGlobal, id=id)
    return render(request, "cliente/actualizar_cliente.html", {"cliente": cliente})


# POST → actualización
def realizar_actualizacion_cliente(request, id):
    cliente = get_object_or_404(ClienteGlobal, id=id)

    cliente.nombre = request.POST["nombre"]
    cliente.apellido = request.POST["apellido"]
    cliente.telefono = request.POST["telefono"]
    cliente.correo = request.POST["correo"]
    cliente.direccion = request.POST["direccion"]
    cliente.save()

    return redirect("ver_cliente")


# DELETE
def borrar_cliente(request, id):
    cliente = get_object_or_404(ClienteGlobal, id=id)
    cliente.delete()
    return redirect("ver_cliente")



# =============================
# ========= PEDIDO ============
# =============================

# CREATE
def agregar_pedido(request):
    if request.method == "POST":
        cliente = ClienteGlobal.objects.get(id=request.POST["cliente"])

        Pedido.objects.create(
            metodo_pago=request.POST["metodo_pago"],
            estado_pedido=request.POST["estado_pedido"],
            impuesto_total=request.POST["impuesto_total"],
            costo_envio=request.POST["costo_envio"],
            direccion_envio=request.POST["direccion_envio"],
            total_neto=request.POST["total_neto"],
            cliente=cliente
        )

        return redirect("ver_pedido")

    clientes = ClienteGlobal.objects.all()
    return render(request, "pedido/agregar_pedido.html", {"clientes": clientes})


# READ
def ver_pedido(request):
    pedidos = Pedido.objects.all()
    return render(request, "pedido/ver_pedido.html", {"pedidos": pedidos})


# GET → mostrar registro
def actualizar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    clientes = ClienteGlobal.objects.all()
    return render(request, "pedido/actualizar_pedido.html", {"pedido": pedido, "clientes": clientes})


# POST → actualizar
def realizar_actualizacion_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)

    pedido.metodo_pago = request.POST["metodo_pago"]
    pedido.estado_pedido = request.POST["estado_pedido"]
    pedido.impuesto_total = request.POST["impuesto_total"]
    pedido.costo_envio = request.POST["costo_envio"]
    pedido.direccion_envio = request.POST["direccion_envio"]
    pedido.total_neto = request.POST["total_neto"]

    cliente = ClienteGlobal.objects.get(id=request.POST["cliente"])
    pedido.cliente = cliente

    pedido.save()
    return redirect("ver_pedido")


# DELETE
def borrar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    pedido.delete()
    return redirect("ver_pedido")
