<div align="center">

# Smart Ticket Classifier

**AI-powered support ticket classification using Claude**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?style=flat&logo=fastapi&logoColor=white)
![Claude](https://img.shields.io/badge/Claude-Haiku_4.5-D4A017?style=flat)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

[English](#english) · [Español](#español)

<br/>

![App Screenshot](assets/Captura%20de%20pantalla%202026-06-10%20184922.png)

</div>

---

## English

### Overview

Smart Ticket Classifier is a REST API that automatically analyzes customer support tickets using Anthropic's Claude AI. It classifies each ticket by urgency, category, and generates a concise summary with a suggested action for the support team.

### Features

- Classifies tickets by **urgency**: high, medium, low
- Detects **category**: billing, technical support, inquiry, complaint
- Generates a one-line **summary** of the problem
- Suggests a concrete **action** for the support team
- Clean error handling for API failures and malformed responses
- Interactive API docs available at `/docs`

### Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | FastAPI |
| AI Model | Claude Haiku 4.5 (Anthropic) |
| Data Validation | Pydantic v2 |
| Server | Uvicorn |

### Project Structure

```
smart-ticket-classifier/
├── main.py          # FastAPI app entry point
├── routes.py        # API endpoints
├── models.py        # Pydantic input/output models
├── analyzer.py      # Claude API integration & analysis logic
├── static/
│   └── index.html   # UI preview (visual reference)
├── requirements.txt
├── .env.example
└── .gitignore
```

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/your-username/smart-ticket-classifier.git
cd smart-ticket-classifier
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Configure environment variables**
```bash
cp .env.example .env
```
Open `.env` and add your Anthropic API key:
```
ANTHROPIC_API_KEY=your_api_key_here
```

> Get your API key at [console.anthropic.com](https://console.anthropic.com)

**5. Run the server**
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### API Usage

#### `POST /analizar`

Analyzes a support ticket and returns classification results.

**Request body:**
```json
{
  "asunto": "My invoice is wrong",
  "cuerpo": "I was charged twice this month for the same subscription.",
  "remitente": "user@example.com"
}
```

**Response:**
```json
{
  "urgencia": "alta",
  "categoria": "facturacion",
  "resumen": "Customer was charged twice for the same subscription.",
  "accion_sugerida": "Check billing history and issue a refund immediately."
}
```

**Error responses:**

| Status | Meaning |
|--------|---------|
| `422` | Malformed AI response |
| `500` | Internal server error |
| `503` | Cannot connect to Anthropic API |

### Interactive Docs

Once the server is running, visit:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

## Español

### Descripción

Smart Ticket Classifier es una API REST que analiza automáticamente tickets de soporte al cliente usando la IA de Anthropic (Claude). Clasifica cada ticket por urgencia, categoría, genera un resumen conciso y sugiere una acción para el equipo de soporte.

### Funcionalidades

- Clasifica tickets por **urgencia**: alta, media, baja
- Detecta la **categoría**: facturación, soporte técnico, consulta, queja
- Genera un **resumen** de una línea del problema
- Sugiere una **acción** concreta para el equipo de soporte
- Manejo de errores robusto ante fallos de API o respuestas malformadas
- Documentación interactiva disponible en `/docs`

### Tecnologías

| Capa | Tecnología |
|------|------------|
| Backend | FastAPI |
| Modelo IA | Claude Haiku 4.5 (Anthropic) |
| Validación de datos | Pydantic v2 |
| Servidor | Uvicorn |

### Estructura del proyecto

```
smart-ticket-classifier/
├── main.py          # Punto de entrada de la app FastAPI
├── routes.py        # Endpoints de la API
├── models.py        # Modelos Pydantic de entrada/salida
├── analyzer.py      # Integración con Claude y lógica de análisis
├── static/
│   └── index.html   # Vista previa de UI (referencia visual)
├── requirements.txt
├── .env.example
└── .gitignore
```

### Instalación

**1. Clonar el repositorio**
```bash
git clone https://github.com/tu-usuario/smart-ticket-classifier.git
cd smart-ticket-classifier
```

**2. Crear y activar entorno virtual**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**3. Instalar dependencias**
```bash
pip install -r requirements.txt
```

**4. Configurar variables de entorno**
```bash
cp .env.example .env
```
Abre `.env` y añade tu API key de Anthropic:
```
ANTHROPIC_API_KEY=tu_api_key_aquí
```

> Obtén tu API key en [console.anthropic.com](https://console.anthropic.com)

**5. Ejecutar el servidor**
```bash
uvicorn main:app --reload
```

La API estará disponible en `http://localhost:8000`

### Uso de la API

#### `POST /analizar`

Analiza un ticket de soporte y devuelve la clasificación.

**Cuerpo de la petición:**
```json
{
  "asunto": "Mi factura es incorrecta",
  "cuerpo": "Me cobraron dos veces este mes por la misma suscripción.",
  "remitente": "usuario@ejemplo.com"
}
```

**Respuesta:**
```json
{
  "urgencia": "alta",
  "categoria": "facturacion",
  "resumen": "Cliente fue cobrado dos veces por la misma suscripción.",
  "accion_sugerida": "Revisar historial de pagos y emitir reembolso de inmediato."
}
```

**Respuestas de error:**

| Estado | Significado |
|--------|-------------|
| `422` | Respuesta malformada de la IA |
| `500` | Error interno del servidor |
| `503` | No se pudo conectar con la API de Anthropic |

### Documentación interactiva

Con el servidor corriendo, visita:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

<div align="center">

Made with Claude · FastAPI · Python

</div>
