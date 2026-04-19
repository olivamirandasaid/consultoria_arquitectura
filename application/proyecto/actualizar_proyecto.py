from domain.proyecto.proyecto import Proyecto


class ActualizarProyecto:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, proyecto_id, nombre, fecha_inicio, fecha_fin, estado, cliente_id, tipo_proyecto_id):
        proyecto = Proyecto(
            nombre,
            fecha_inicio,
            fecha_fin,
            estado,
            cliente_id,
            tipo_proyecto_id
        )
        proyecto.validar()

        return self.repositorio.actualizar(
            proyecto_id,
            proyecto.nombre,
            proyecto.fecha_inicio,
            proyecto.fecha_fin,
            proyecto.estado,
            proyecto.cliente_id,
            proyecto.tipo_proyecto_id
        )