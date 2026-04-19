from sqlalchemy import Column, Integer, String, Date, ForeignKey
from infrastructure.database.conexion import Base


class ProyectoModel(Base):
    __tablename__ = "proyectos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(150), nullable=False, unique=True)
    fecha_inicio = Column(Date, nullable=False)
    fecha_fin = Column(Date, nullable=False)
    estado = Column(String(50), nullable=False)

    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)
    tipo_proyecto_id = Column(Integer, ForeignKey("tipos_proyecto.id"), nullable=False)