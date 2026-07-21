from decimal import Decimal
import json

from django.shortcuts import render, redirect
from django.contrib import messages

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .forms import ClienteForm, ProductoForm, FacturaForm
from .models import Cliente, Producto, Factura, DetalleFactura

from .serializers import (
    ProductoSerializer,
    ClienteSerializer,
    FacturaSerializer,
    DetalleFacturaSerializer,
)

from .services.producto_service import (
    obtener_productos,
    obtener_producto,
    crear_producto,
    actualizar_producto,
    eliminar_producto,
)

from .services.cliente_service import (
    obtener_clientes,
    obtener_cliente,
    crear_cliente,
    actualizar_cliente,
    eliminar_cliente as eliminar_cliente_service,
)

from .services.factura_service import (
    obtener_facturas,
    obtener_factura,
    crear_factura,
    actualizar_factura,
    eliminar_factura as eliminar_factura_service,
)

# ==========================
# INICIO
# ==========================

def inicio(request):
    return render(request, "facturas/inicio.html")


# ==========================
# CLIENTES
# ==========================

def lista_clientes(request):

    clientes = Cliente.objects.all()

    return render(
        request,
        "facturas/clientes.html",
        {"clientes": clientes},
    )


def nuevo_cliente(request):

    if request.method == "POST":

        formulario = ClienteForm(request.POST)

        if formulario.is_valid():

            formulario.save()

            messages.success(
                request,
                "Cliente registrado correctamente.",
            )

            return redirect("clientes")

    else:

        formulario = ClienteForm()

    return render(
        request,
        "facturas/nuevo_cliente.html",
        {"formulario": formulario},
    )


def editar_cliente(request, id):

    cliente = Cliente.objects.get(id=id)

    if request.method == "POST":

        formulario = ClienteForm(
            request.POST,
            instance=cliente,
        )

        if formulario.is_valid():

            formulario.save()

            messages.success(
                request,
                "Cliente actualizado correctamente.",
            )

            return redirect("clientes")

    else:

        formulario = ClienteForm(
            instance=cliente,
        )

    return render(
        request,
        "facturas/editar_cliente.html",
        {"formulario": formulario},
    )


def eliminar_cliente(request, id):

    cliente = Cliente.objects.get(id=id)

    cliente.delete()

    messages.success(
        request,
        "Cliente eliminado correctamente.",
    )

    return redirect("clientes")

# ==========================
# PRODUCTOS
# ==========================

def lista_productos(request):

    productos = Producto.objects.all()

    return render(
        request,
        "facturas/productos.html",
        {
            "productos": productos
        }
    )


def nuevo_producto(request):

    if request.method == "POST":

        formulario = ProductoForm(request.POST)

        if formulario.is_valid():

            formulario.save()

            messages.success(
                request,
                "Producto registrado correctamente."
            )

            return redirect("productos")

    else:

        formulario = ProductoForm()

    return render(
        request,
        "facturas/nuevo_producto.html",
        {
            "formulario": formulario
        }
    )


def editar_producto(request, id):

    producto = Producto.objects.get(id=id)

    if request.method == "POST":

        formulario = ProductoForm(
            request.POST,
            instance=producto
        )

        if formulario.is_valid():

            formulario.save()

            messages.success(
                request,
                "Producto actualizado correctamente."
            )

            return redirect("productos")

    else:

        formulario = ProductoForm(
            instance=producto
        )

    return render(
        request,
        "facturas/editar_producto.html",
        {
            "formulario": formulario
        }
    )


def eliminar_producto(request, id):

    producto = Producto.objects.get(id=id)

    producto.delete()

    messages.success(
        request,
        "Producto eliminado correctamente."
    )

    return redirect("productos")

# ==========================
# FACTURAS
# ==========================

def lista_facturas(request):

    facturas = Factura.objects.all()

    return render(
        request,
        "facturas/facturas.html",
        {
            "facturas": facturas
        }
    )


def nueva_factura(request):

    if request.method == "POST":

        formulario = FacturaForm(request.POST)

        if formulario.is_valid():

            factura = formulario.save(commit=False)

            ultimo = Factura.objects.count() + 1

            factura.numero_factura = f"FAC-{ultimo:05d}"

            detalle = json.loads(
                request.POST.get("detalle")
            )

            subtotal = Decimal("0.00")

            for item in detalle:

                subtotal += (
                    Decimal(str(item["precio"]))
                    * item["cantidad"]
                )

            factura.subtotal = subtotal
            factura.iva = subtotal * Decimal("0.19")
            factura.total = factura.subtotal + factura.iva

            factura.save()

            for item in detalle:

                producto = Producto.objects.get(
                    id=item["id"]
                )

                DetalleFactura.objects.create(
                    factura=factura,
                    producto=producto,
                    cantidad=item["cantidad"],
                    precio_unitario=item["precio"],
                    subtotal=Decimal(str(item["precio"]))
                    * item["cantidad"],
                )

                producto.stock -= item["cantidad"]

                producto.save()

            messages.success(
                request,
                "Factura creada correctamente."
            )

            return redirect("facturas")

        else:

            print(formulario.errors)

    else:

        formulario = FacturaForm()

    productos = Producto.objects.all()

    return render(
        request,
        "facturas/nueva_factura.html",
        {
            "formulario": formulario,
            "productos": productos,
        },
    )


def detalle_factura(request, id):

    factura = Factura.objects.get(id=id)

    detalles = DetalleFactura.objects.filter(
        factura=factura
    )

    return render(
        request,
        "facturas/detalle_factura.html",
        {
            "factura": factura,
            "detalles": detalles,
        },
    )

# ==========================
# API PRODUCTOS
# ==========================

@api_view(["GET"])
def api_productos(request):

    productos = obtener_productos()

    serializer = ProductoSerializer(
        productos,
        many=True
    )

    return Response(serializer.data)


@api_view(["GET"])
def api_producto(request, id):

    producto = obtener_producto(id)

    serializer = ProductoSerializer(producto)

    return Response(serializer.data)


@api_view(["POST"])
def api_crear_producto(request):

    producto = crear_producto(request.data)

    serializer = ProductoSerializer(producto)

    return Response(serializer.data)


@api_view(["PUT"])
def api_actualizar_producto(request, id):

    producto = actualizar_producto(
        id,
        request.data
    )

    serializer = ProductoSerializer(producto)

    return Response(serializer.data)


@api_view(["DELETE"])
def api_eliminar_producto(request, id):

    eliminar_producto(id)

    return Response({
        "mensaje": "Producto eliminado"
    })


# ==========================
# API CLIENTES
# ==========================

@api_view(["GET"])
def api_clientes(request):

    clientes = obtener_clientes()

    serializer = ClienteSerializer(
        clientes,
        many=True
    )

    return Response(serializer.data)


@api_view(["GET"])
def api_cliente(request, id):

    cliente = obtener_cliente(id)

    serializer = ClienteSerializer(cliente)

    return Response(serializer.data)


@api_view(["POST"])
def api_crear_cliente(request):

    cliente = crear_cliente(request.data)

    serializer = ClienteSerializer(cliente)

    return Response(serializer.data)


@api_view(["PUT"])
def api_actualizar_cliente(request, id):

    cliente = actualizar_cliente(
        id,
        request.data
    )

    serializer = ClienteSerializer(cliente)

    return Response(serializer.data)


@api_view(["DELETE"])
def api_eliminar_cliente(request, id):

    eliminar_cliente_service(id)

    return Response({
        "mensaje": "Cliente eliminado"
    })

# ==========================
# API FACTURAS
# ==========================

@api_view(["GET"])
def api_facturas(request):
    facturas = obtener_facturas()
    serializer = FacturaSerializer(facturas, many=True)
    return Response(serializer.data)


@api_view(["GET"])
def api_factura(request, id):
    factura = obtener_factura(id)
    serializer = FacturaSerializer(factura)
    return Response(serializer.data)


@api_view(["POST"])
def api_crear_factura(request):
    factura = crear_factura(request.data)
    serializer = FacturaSerializer(factura)
    return Response(serializer.data)


@api_view(["PUT"])
def api_actualizar_factura(request, id):
    factura = actualizar_factura(id, request.data)
    serializer = FacturaSerializer(factura)
    return Response(serializer.data)


@api_view(["DELETE"])
def api_eliminar_factura(request, id):
    eliminar_factura_service(id)
    return Response({"mensaje": "Factura eliminada"})