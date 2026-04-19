class EliminarProyecto:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, proyecto_id):
        self.repositorio.eliminar(proyecto_id)