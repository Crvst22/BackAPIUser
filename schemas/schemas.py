from pydantic import BaseModel
from typing import Optional
from datetime import datetime

from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class UsuarioCreate(BaseModel):
    nombre: str
    tipo_identificacion: str
    numero_identificacion: str
    correo_electronico: Optional[str]
    telefono: Optional[str]
    direccion: Optional[str]
    provincia: Optional[str]
    canton: Optional[str]
    distrito: Optional[str]
    codigo_postal: Optional[str]
    tipo_usuario: str

class UsuarioUpdate(BaseModel):
    nombre: Optional[str]
    tipo_identificacion: Optional[str]
    numero_identificacion: Optional[str]
    correo_electronico: Optional[str]
    telefono: Optional[str]
    direccion: Optional[str]
    provincia: Optional[str]
    canton: Optional[str]
    distrito: Optional[str]
    codigo_postal: Optional[str]
    tipo_usuario: Optional[str]

class FacturaCreate(BaseModel):
    numero_factura: str
    usuario_id: int
    fecha_emision: datetime
    condicion_venta: str
    plazo_credito: Optional[int] = 0
    medio_pago: str
    moneda: Optional[str] = "CRC"
    tipo_cambio: Optional[float] = 1.0000
    subtotal: float
    descuento: Optional[float] = 0.00
    impuesto: Optional[float] = 0.00
    total: float
    clave_hacienda: Optional[str]
    estado: Optional[str] = "pendiente"
    fecha_envio: Optional[datetime]

class FacturaUpdate(BaseModel):
    numero_factura: Optional[str]
    usuario_id: Optional[int]
    fecha_emision: Optional[datetime]
    condicion_venta: Optional[str]
    plazo_credito: Optional[int]
    medio_pago: Optional[str]
    moneda: Optional[str]
    tipo_cambio: Optional[float]
    subtotal: Optional[float]
    descuento: Optional[float]
    impuesto: Optional[float]
    total: Optional[float]
    clave_hacienda: Optional[str]
    estado: Optional[str]
    fecha_envio: Optional[datetime]
