from sqlalchemy import Column, Integer, String, Numeric
from db import Base

class Incidencia(Base):
    __tablename__ = "incidencias"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    titulo = Column(String(100), nullable=False)
    descripcion = Column(String(100), nullable=False)
    prioridad = Column(String(100), nullable=False)
    estado = Column(String(100), nullable=False)