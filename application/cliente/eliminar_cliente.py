class EliminarCliente:
    def __init__(self, cliente_repository):
        self.cliente_repository = cliente_repository

    def ejecutar(self, cliente_id):
        self.cliente_repository.eliminar(cliente_id)