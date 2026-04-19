from domain.proyecto.proyecto import Proyecto


class RegistrarProyecto:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, nombre, fecha_inicio, fecha_fin, estado, cliente_id, tipo_proyecto_id):
        proyecto = Proyecto(
            nombre,
            fecha_inicio,
            fecha_fin,
            estado,
            cliente_id,
            tipo_proyecto_id
        )
        proyecto.validar()
        return self.repositorio.guardar(proyecto)