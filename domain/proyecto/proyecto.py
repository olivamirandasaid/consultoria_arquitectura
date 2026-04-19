from datetime import date


class Proyecto:
    def __init__(self, nombre, fecha_inicio, fecha_fin, estado, cliente_id, tipo_proyecto_id):
        self.nombre = nombre.strip()
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.estado = estado.strip()
        self.cliente_id = cliente_id
        self.tipo_proyecto_id = tipo_proyecto_id

    def validar(self):
        if not self.nombre:
            raise ValueError("El nombre del proyecto es obligatorio.")

        if not self.estado:
            raise ValueError("El estado del proyecto es obligatorio.")

        if not self.cliente_id:
            raise ValueError("Debe seleccionar un cliente.")

        if not self.tipo_proyecto_id:
            raise ValueError("Debe seleccionar un tipo de proyecto.")

        if self.fecha_fin < self.fecha_inicio:
            raise ValueError("La fecha fin no puede ser menor que la fecha inicio.")