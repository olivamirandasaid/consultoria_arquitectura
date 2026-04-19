from domain.cliente.cliente import Cliente


class ActualizarCliente:
    def __init__(self, cliente_repository):
        self.cliente_repository = cliente_repository

    def ejecutar(self, cliente_id, nombre, telefono, correo, ocupacion):
        cliente = Cliente(nombre, telefono, correo, ocupacion)
        cliente.validar()

        return self.cliente_repository.actualizar(
            cliente_id,
            cliente.nombre,
            cliente.telefono,
            cliente.correo,
            cliente.ocupacion
        )