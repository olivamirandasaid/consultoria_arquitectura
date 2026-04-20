from datetime import date
from application.proyecto.registrar_proyecto import RegistrarProyecto
from infrastructure.repositorios.proyecto_repositorio import ProyectoRepository


def main():
    caso = RegistrarProyecto(ProyectoRepository())

    proyecto = caso.ejecutar(
        nombre="casa de construccion",
        fecha_inicio=date(2026, 4, 18),
        fecha_fin=date(2026, 6, 30),
        estado="Activo",
        cliente_id=1,
        tipo_proyecto_id=1
    )

    print("Proyecto guardado correctamente:", proyecto.nombre)


if __name__ == "__main__":
    main()