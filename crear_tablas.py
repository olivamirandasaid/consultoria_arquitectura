from infrastructure.database.conexion import Base, engine
from infrastructure.database.cliente_model import ClienteModel
from infrastructure.database.tipo_proyecto_model import TipoProyectoModel
from infrastructure.database.proyecto_model import ProyectoModel

print("Iniciando creación de tablas...")

Base.metadata.create_all(bind=engine)

print("Tablas creadas correctamente.")