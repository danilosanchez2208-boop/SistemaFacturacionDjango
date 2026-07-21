from facturas.models import Producto


def obtener_productos():
    return Producto.objects.all()


def obtener_producto(id):
    return Producto.objects.get(id=id)


def crear_producto(datos):
    producto = Producto.objects.create(
        codigo=datos["codigo"],
        nombre=datos["nombre"],
        precio=datos["precio"],
        stock=datos["stock"]
    )
    return producto


def actualizar_producto(id, datos):
    producto = Producto.objects.get(id=id)

    producto.codigo = datos["codigo"]
    producto.nombre = datos["nombre"]
    producto.precio = datos["precio"]
    producto.stock = datos["stock"]

    producto.save()

    return producto


def eliminar_producto(id):
    producto = Producto.objects.get(id=id)
    producto.delete()