import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent))

from fastapi import FastAPI
from infraestructura.adapters.user_repo_memory import UserRepoMemory
from application.services.user_service import UserService
from infraestructura.api.routes import build_user_router

app = FastAPI(title="Microservicio Usuarios", version="1.0")

repo = UserRepoMemory()
service = UserService(repo)

app.include_router(build_user_router(service))

@app.get("/")
def root():
    return {"mensaje": "Microservicio Usuarios funcionando"}
