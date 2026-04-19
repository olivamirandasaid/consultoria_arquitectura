class TipoProyecto:
    def __init__(self, nombre, descripcion):
        self.nombre = nombre.strip()
        self.descripcion = descripcion.strip()

    def validar(self):
        if not self.nombre:
            raise ValueError("El nombre del tipo de proyecto es obligatorio.")