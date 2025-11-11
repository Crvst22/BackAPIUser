from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, DECIMAL
from sqlalchemy.orm import relationship
from database.database import Base

class Usuario(Base):
    __tablename__ = "usuario"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    tipo_identificacion = Column(String(2), nullable=False)  # '01', '02', etc.
    numero_identificacion = Column(String(20), unique=True, nullable=False)
    correo_electronico = Column(String(100))
    telefono = Column(String(20))
    direccion = Column(Text)
    provincia = Column(String(50))
    canton = Column(String(50))
    distrito = Column(String(50))
    codigo_postal = Column(String(10))
    tipo_usuario = Column(String(10), nullable=False)  # 'emisor' o 'receptor'
    fecha_registro = Column(DateTime)

    facturas = relationship("Factura", back_populates="usuario")

class Factura(Base):
    __tablename__ = "factura"

    id = Column(Integer, primary_key=True, index=True)
    numero_factura = Column(String(20), unique=True, nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuario.id"), nullable=False)
    fecha_emision = Column(DateTime, nullable=False)
    condicion_venta = Column(String(2), nullable=False)  # '01', '02', etc.
    plazo_credito = Column(Integer, default=0)
    medio_pago = Column(String(2), nullable=False)  # '01', '02', etc.
    moneda = Column(String(3), default="CRC")
    tipo_cambio = Column(DECIMAL(10, 4), default=1.0000)
    subtotal = Column(DECIMAL(12, 2), nullable=False)
    descuento = Column(DECIMAL(12, 2), default=0.00)
    impuesto = Column(DECIMAL(12, 2), default=0.00)
    total = Column(DECIMAL(12, 2), nullable=False)
    clave_hacienda = Column(String(50))
    estado = Column(String(15), default="pendiente")
    fecha_envio = Column(DateTime)

    usuario = relationship("Usuario", back_populates="facturas")
