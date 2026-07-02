from decimal import Decimal
import json

from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import ClienteForm, ProductoForm, FacturaForm
from .models import Cliente, Producto, Factura, DetalleFactura


# ==========================
# INICIO
# ==========================

def inicio(request):
    return render(request, 'facturas/inicio.html')


# ==========================
# CLIENTES
# ==========================

def lista_clientes(request):

    clientes = Cliente.objects.all()

    return render(request, 'facturas/clientes.html', {
        'clientes': clientes
    })


def nuevo_cliente(request):

    if request.method == 'POST':

        formulario = ClienteForm(request.POST)

        if formulario.is_valid():

            formulario.save()
            messages.success(request, "Cliente registrado correctamente.")
            return redirect('clientes')

    else:

        formulario = ClienteForm()

    return render(request, 'facturas/nuevo_cliente.html', {
        'formulario': formulario
    })


def editar_cliente(request, id):

    cliente = Cliente.objects.get(id=id)

    if request.method == 'POST':

        formulario = ClienteForm(request.POST, instance=cliente)

        if formulario.is_valid():

            formulario.save()
            messages.success(request, "Cliente actualizado correctamente.")
            return redirect('clientes')

    else:

        formulario = ClienteForm(instance=cliente)

    return render(request, 'facturas/editar_cliente.html', {
        'formulario': formulario
    })


def eliminar_cliente(request, id):

    cliente = Cliente.objects.get(id=id)
    cliente.delete()

    messages.success(request, "Cliente eliminado correctamente.")

    return redirect('clientes')


# ==========================
# PRODUCTOS
# ==========================

def lista_productos(request):

    productos = Producto.objects.all()

    return render(request, 'facturas/productos.html', {
        'productos': productos
    })


def nuevo_producto(request):

    if request.method == 'POST':

        formulario = ProductoForm(request.POST)

        if formulario.is_valid():

            formulario.save()
            messages.success(request, "Producto registrado correctamente.")
            return redirect('productos')

    else:

        formulario = ProductoForm()

    return render(request, 'facturas/nuevo_producto.html', {
        'formulario': formulario
    })


def editar_producto(request, id):

    producto = Producto.objects.get(id=id)

    if request.method == 'POST':

        formulario = ProductoForm(request.POST, instance=producto)

        if formulario.is_valid():

            formulario.save()
            messages.success(request, "Producto actualizado correctamente.")
            return redirect('productos')

    else:

        formulario = ProductoForm(instance=producto)

    return render(request, 'facturas/editar_producto.html', {
        'formulario': formulario
    })


def eliminar_producto(request, id):

    producto = Producto.objects.get(id=id)
    producto.delete()

    messages.success(request, "Producto eliminado correctamente.")

    return redirect('productos')


# ==========================
# FACTURAS
# ==========================

def lista_facturas(request):

    facturas = Factura.objects.all()

    return render(request, 'facturas/facturas.html', {
        'facturas': facturas
    })


def nueva_factura(request):

    if request.method == 'POST':

        formulario = FacturaForm(request.POST)

        if formulario.is_valid():

            factura = formulario.save(commit=False)

            ultimo = Factura.objects.count() + 1
            factura.numero_factura = f"FAC-{ultimo:05d}"

            detalle = json.loads(request.POST.get("detalle"))

            subtotal = Decimal("0.00")

            for item in detalle:
                subtotal += Decimal(str(item["precio"])) * item["cantidad"]

            factura.subtotal = subtotal
            factura.iva = subtotal * Decimal("0.19")
            factura.total = factura.subtotal + factura.iva

            factura.save()

            for item in detalle:

                producto = Producto.objects.get(id=item["id"])

                DetalleFactura.objects.create(
                    factura=factura,
                    producto=producto,
                    cantidad=item["cantidad"],
                    precio_unitario=item["precio"],
                    subtotal=Decimal(str(item["precio"])) * item["cantidad"]
                )

                producto.stock -= item["cantidad"]
                producto.save()

            messages.success(request, "Factura creada correctamente.")

            return redirect('facturas')

        else:

            print(formulario.errors)

    else:

        formulario = FacturaForm()

    productos = Producto.objects.all()

    return render(request, 'facturas/nueva_factura.html', {
        'formulario': formulario,
        'productos': productos
    })


def detalle_factura(request, id):

    factura = Factura.objects.get(id=id)

    detalles = DetalleFactura.objects.filter(factura=factura)

    return render(request, 'facturas/detalle_factura.html', {
        'factura': factura,
        'detalles': detalles
    })