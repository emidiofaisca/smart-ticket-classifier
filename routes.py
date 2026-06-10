from fastapi import APIRouter, HTTPException
from models import TicketEntrada, TicketAnalizado
from analyzer import analizar_ticket

router = APIRouter()

@router.post("/analizar", response_model=TicketAnalizado)
def analizar(ticket: TicketEntrada):
    try:
        return analizar_ticket(
            asunto=ticket.asunto,
            cuerpo=ticket.cuerpo,
            remitente=ticket.remitente
        )
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))