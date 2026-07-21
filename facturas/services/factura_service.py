from facturas.models import Factura


def obtener_facturas():
    return Factura.objects.all()


def obtener_factura(id):
    return Factura.objects.get(id=id)


def crear_factura(datos):
    return Factura.objects.create(
        numero_factura=datos["numero_factura"],
        fecha=datos["fecha"],
        cliente_id=datos["cliente"],
        subtotal=datos["subtotal"],
        iva=datos["iva"],
        total=datos["total"],
    )


def actualizar_factura(id, datos):
    factura = Factura.objects.get(id=id)

    factura.numero_factura = datos["numero_factura"]
    factura.fecha = datos["fecha"]
    factura.cliente_id = datos["cliente"]
    factura.subtotal = datos["subtotal"]
    factura.iva = datos["iva"]
    factura.total = datos["total"]

    factura.save()

    return factura


def eliminar_factura(id):
    Factura.objects.get(id=id).delete()