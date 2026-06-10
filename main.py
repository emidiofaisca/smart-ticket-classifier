from fastapi import FastAPI
from routes import router
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="Smart Ticket Classifier",
    description="Clasifica emails y tickets de soporte usando IA",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(router)

@app.get("/")
def index():
    return FileResponse("static/index.html")