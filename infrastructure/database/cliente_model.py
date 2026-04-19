from sqlalchemy import Column, Integer, String
from infrastructure.database.conexion import Base

class ClienteModel(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    telefono = Column(String(20), nullable=False, unique=True)
    correo = Column(String(100), nullable=False, unique=True)
    ocupacion = Column(String(100), nullable=False)