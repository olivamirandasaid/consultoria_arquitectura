from infrastructure.database.conexion import SessionLocal
from infrastructure.database.proyecto_model import ProyectoModel
from infrastructure.database.cliente_model import ClienteModel
from infrastructure.database.tipo_proyecto_model import TipoProyectoModel


class ProyectoRepository:
    def guardar(self, proyecto):
        session = SessionLocal()

        try:
            existente = session.query(ProyectoModel).filter(
                ProyectoModel.nombre == proyecto.nombre
            ).first()

            if existente:
                raise ValueError("Ya existe un proyecto con ese nombre.")

            cliente = session.query(ClienteModel).filter(
                ClienteModel.id == proyecto.cliente_id
            ).first()

            if not cliente:
                raise ValueError("El cliente seleccionado no existe.")

            tipo = session.query(TipoProyectoModel).filter(
                TipoProyectoModel.id == proyecto.tipo_proyecto_id
            ).first()

            if not tipo:
                raise ValueError("El tipo de proyecto seleccionado no existe.")

            nuevo = ProyectoModel(
                nombre=proyecto.nombre,
                fecha_inicio=proyecto.fecha_inicio,
                fecha_fin=proyecto.fecha_fin,
                estado=proyecto.estado,
                cliente_id=proyecto.cliente_id,
                tipo_proyecto_id=proyecto.tipo_proyecto_id
            )

            session.add(nuevo)
            session.commit()

            return proyecto

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()

    def listar_todos(self):
        session = SessionLocal()

        try:
            return session.query(ProyectoModel).order_by(ProyectoModel.id.asc()).all()
        finally:
            session.close()

    def actualizar(self, proyecto_id, nombre, fecha_inicio, fecha_fin, estado, cliente_id, tipo_proyecto_id):
        session = SessionLocal()

        try:
            proyecto = session.query(ProyectoModel).filter(
                ProyectoModel.id == proyecto_id
            ).first()

            if not proyecto:
                raise ValueError("Proyecto no encontrado.")

            duplicado = session.query(ProyectoModel).filter(
                (ProyectoModel.nombre == nombre) &
                (ProyectoModel.id != proyecto_id)
            ).first()

            if duplicado:
                raise ValueError("Ya existe otro proyecto con ese nombre.")

            proyecto.nombre = nombre
            proyecto.fecha_inicio = fecha_inicio
            proyecto.fecha_fin = fecha_fin
            proyecto.estado = estado
            proyecto.cliente_id = cliente_id
            proyecto.tipo_proyecto_id = tipo_proyecto_id

            session.commit()
            return proyecto

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()

    def eliminar(self, proyecto_id):
        session = SessionLocal()

        try:
            proyecto = session.query(ProyectoModel).filter(
                ProyectoModel.id == proyecto_id
            ).first()

            if not proyecto:
                raise ValueError("Proyecto no encontrado.")

            session.delete(proyecto)
            session.commit()

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()