from domain.tipo_proyecto.tipo_proyecto import TipoProyecto


class RegistrarTipoProyecto:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, nombre, descripcion):
        tipo = TipoProyecto(nombre, descripcion)
        tipo.validar()
        return self.repositorio.guardar(tipo)