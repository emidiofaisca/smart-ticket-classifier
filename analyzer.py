import anthropic
import json
import os
from models import TicketAnalizado

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def analizar_ticket(asunto: str, cuerpo: str, remitente: str = None) -> TicketAnalizado:
    remitente_info = f"Remitente: {remitente}" if remitente else "Remitente: desconocido"

    prompt = f"""Eres un asistente de soporte técnico. Analiza este ticket y responde SOLO con un JSON válido, sin texto adicional.

{remitente_info}
Asunto: {asunto}
Mensaje: {cuerpo}

Responde exactamente con este formato:
{{
    "urgencia": "alta/media/baja",
    "categoria": "facturacion/soporte_tecnico/consulta/queja",
    "resumen": "una sola frase explicando el problema",
    "accion_sugerida": "qué debería hacer el equipo de soporte"
}}"""

    try:
        mensaje = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}]
        )
        texto = mensaje.content[0].text.strip()
        texto = texto.replace("```json", "").replace("```", "").strip()
        respuesta = json.loads(texto)
        return TicketAnalizado(**respuesta)

    except anthropic.APIConnectionError:
        raise ConnectionError("Could not connect to the Anthropic API. Check your internet connection.")
    except anthropic.RateLimitError:
        raise RuntimeError("Rate limit reached. Please wait a moment and try again.")
    except anthropic.AuthenticationError:
        raise RuntimeError("Invalid API key. Check your ANTHROPIC_API_KEY environment variable.")
    except anthropic.APIStatusError as e:
        raise RuntimeError(f"Anthropic API error {e.status_code}: {e.message}")
    except json.JSONDecodeError:
        raise ValueError("The AI returned a malformed response. Please try again.")
    except Exception as e:
        raise RuntimeError(f"Unexpected error while analyzing ticket: {str(e)}")