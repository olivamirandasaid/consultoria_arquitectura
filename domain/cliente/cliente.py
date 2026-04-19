class Cliente:
    def __init__(self, nombre, telefono, correo, ocupacion):
        self.nombre = nombre.strip()
        self.telefono = telefono.strip()
        self.correo = correo.strip()
        self.ocupacion = ocupacion.strip()

    def validar(self):
        if not self.nombre:
            raise ValueError("El nombre es obligatorio.")

        if not self.telefono:
            raise ValueError("El teléfono es obligatorio.")

        if not self.correo:
            raise ValueError("El correo es obligatorio.")

        if "@" not in self.correo or "." not in self.correo:
            raise ValueError("El correo no tiene un formato válido.")

        if len(self.telefono) < 7:
            raise ValueError("El teléfono no tiene un formato válido.")