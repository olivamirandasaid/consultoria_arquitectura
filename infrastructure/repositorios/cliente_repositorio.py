from infrastructure.database.conexion import SessionLocal
from infrastructure.database.cliente_model import ClienteModel


class ClienteRepository:
    def guardar(self, cliente):
        session = SessionLocal()

        try:
            existente = session.query(ClienteModel).filter(
                (ClienteModel.correo == cliente.correo) |
                (ClienteModel.telefono == cliente.telefono)
            ).first()

            if existente:
                raise ValueError("Ya existe un cliente con ese correo o teléfono.")

            nuevo_cliente = ClienteModel(
                nombre=cliente.nombre,
                telefono=cliente.telefono,
                correo=cliente.correo,
                ocupacion=cliente.ocupacion
            )

            session.add(nuevo_cliente)
            session.commit()

            return cliente

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()

    def listar_todos(self):
        session = SessionLocal()

        try:
            clientes = session.query(ClienteModel).order_by(ClienteModel.id.asc()).all()
            return clientes
        finally:
            session.close()

    def obtener_por_id(self, cliente_id):
        session = SessionLocal()

        try:
            cliente = session.query(ClienteModel).filter(ClienteModel.id == cliente_id).first()
            return cliente
        finally:
            session.close()

    def actualizar(self, cliente_id, nombre, telefono, correo, ocupacion):
        session = SessionLocal()

        try:
            cliente = session.query(ClienteModel).filter(ClienteModel.id == cliente_id).first()

            if not cliente:
                raise ValueError("Cliente no encontrado.")

            duplicado = session.query(ClienteModel).filter(
                ((ClienteModel.correo == correo) | (ClienteModel.telefono == telefono)) &
                (ClienteModel.id != cliente_id)
            ).first()

            if duplicado:
                raise ValueError("Ya existe otro cliente con ese correo o teléfono.")

            cliente.nombre = nombre
            cliente.telefono = telefono
            cliente.correo = correo
            cliente.ocupacion = ocupacion

            session.commit()
            return cliente

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()

    def eliminar(self, cliente_id):
        session = SessionLocal()

        try:
            cliente = session.query(ClienteModel).filter(ClienteModel.id == cliente_id).first()

            if not cliente:
                raise ValueError("Cliente no encontrado.")

            session.delete(cliente)
            session.commit()

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()