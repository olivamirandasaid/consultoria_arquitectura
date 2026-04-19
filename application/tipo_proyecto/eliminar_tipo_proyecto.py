class EliminarTipoProyecto:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, tipo_id):
        self.repositorio.eliminar(tipo_id)