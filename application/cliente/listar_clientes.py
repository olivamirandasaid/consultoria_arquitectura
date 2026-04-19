class ListarClientes:
    def __init__(self, cliente_repository):
        self.cliente_repository = cliente_repository

    def ejecutar(self):
        return self.cliente_repository.listar_todos()