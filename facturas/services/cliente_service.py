from facturas.models import Cliente


def obtener_clientes():
    return Cliente.objects.all()


def obtener_cliente(id):
    return Cliente.objects.get(id=id)


def crear_cliente(datos):
    return Cliente.objects.create(
        documento=datos["documento"],
        nombre=datos["nombre"],
        telefono=datos["telefono"],
        correo=datos["correo"]
    )


def actualizar_cliente(id, datos):
    cliente = Cliente.objects.get(id=id)

    cliente.documento = datos["documento"]
    cliente.nombre = datos["nombre"]
    cliente.telefono = datos["telefono"]
    cliente.correo = datos["correo"]

    cliente.save()

    return cliente


def eliminar_cliente(id):
    cliente = Cliente.objects.get(id=id)
    cliente.delete()