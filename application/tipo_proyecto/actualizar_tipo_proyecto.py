from domain.tipo_proyecto.tipo_proyecto import TipoProyecto


class ActualizarTipoProyecto:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, tipo_id, nombre, descripcion):
        tipo = TipoProyecto(nombre, descripcion)
        tipo.validar()
        return self.repositorio.actualizar(tipo_id, tipo.nombre, tipo.descripcion)