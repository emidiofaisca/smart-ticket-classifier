from pydantic import BaseModel
from typing import Optional

class TicketEntrada(BaseModel):
    asunto: str
    cuerpo: str
    remitente: Optional[str] = None

class TicketAnalizado(BaseModel):
    urgencia: str        # alta, media, baja
    categoria: str       # facturacion, soporte_tecnico, consulta, queja
    resumen: str         # una línea explicando el problema
    accion_sugerida: str # qué debería hacer el equipo