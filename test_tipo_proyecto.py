from application.tipo_proyecto.registrar_tipo_proyecto import RegistrarTipoProyecto
from infrastructure.repositorios.tipo_proyecto_repositorio import TipoProyectoRepository


def main():
    caso = RegistrarTipoProyecto(TipoProyectoRepository())

    tipo_guardado = caso.ejecutar(
        nombre="Arquitectura",
        descripcion="Proyectos arquitectónicos generales"
    )

    print("Tipo de proyecto guardado correctamente:", tipo_guardado.nombre)


if __name__ == "__main__":
    main()