from infrastructure.database.conexion import SessionLocal
from infrastructure.database.tipo_proyecto_model import TipoProyectoModel


class TipoProyectoRepository:
    def guardar(self, tipo_proyecto):
        session = SessionLocal()
        try:
            existente = session.query(TipoProyectoModel).filter(
                TipoProyectoModel.nombre == tipo_proyecto.nombre
            ).first()

            if existente:
                raise ValueError("Ya existe un tipo de proyecto con ese nombre.")

            nuevo = TipoProyectoModel(
                nombre=tipo_proyecto.nombre,
                descripcion=tipo_proyecto.descripcion
            )

            session.add(nuevo)
            session.commit()

            return tipo_proyecto
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def listar_todos(self):
        session = SessionLocal()
        try:
            return session.query(TipoProyectoModel).order_by(TipoProyectoModel.id.asc()).all()
        finally:
            session.close()

    def actualizar(self, tipo_id, nombre, descripcion):
        session = SessionLocal()
        try:
            tipo = session.query(TipoProyectoModel).filter(TipoProyectoModel.id == tipo_id).first()

            if not tipo:
                raise ValueError("Tipo de proyecto no encontrado.")

            duplicado = session.query(TipoProyectoModel).filter(
                (TipoProyectoModel.nombre == nombre) &
                (TipoProyectoModel.id != tipo_id)
            ).first()

            if duplicado:
                raise ValueError("Ya existe otro tipo de proyecto con ese nombre.")

            tipo.nombre = nombre
            tipo.descripcion = descripcion
            session.commit()

            return tipo
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def eliminar(self, tipo_id):
        session = SessionLocal()
        try:
            tipo = session.query(TipoProyectoModel).filter(TipoProyectoModel.id == tipo_id).first()

            if not tipo:
                raise ValueError("Tipo de proyecto no encontrado.")

            session.delete(tipo)
            session.commit()
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()