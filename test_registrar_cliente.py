from application.cliente.registrar_cliente import RegistrarCliente
from infrastructure.repositorios.cliente_repositorio import ClienteRepository


def main():
    caso_de_uso = RegistrarCliente(ClienteRepository())

    cliente_guardado = caso_de_uso.ejecutar(
    nombre="María López",
    telefono="71111111",
    correo="maria@gmail.com",
    ocupacion="Diseñadora"
)

    print("Cliente guardado correctamente:", cliente_guardado.nombre)


if __name__ == "__main__":
    main()