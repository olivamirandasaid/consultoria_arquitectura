from domain.cliente.cliente import Cliente


class RegistrarCliente:
    def __init__(self, cliente_repository):
        self.cliente_repository = cliente_repository

    def ejecutar(self, nombre, telefono, correo, ocupacion):
        cliente = Cliente(nombre, telefono, correo, ocupacion)
        cliente.validar()
        return self.cliente_repository.guardar(cliente)