from sqlalchemy import Column, Integer, String
from infrastructure.database.conexion import Base


class TipoProyectoModel(Base):
    __tablename__ = "tipos_proyecto"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False, unique=True)
    descripcion = Column(String(255), nullable=True)