from fastapi import FastAPI
from infraestructura.adapters.order_repo_memory import OrderRepoMemory
from application.services.order_service import OrderService
from infraestructura.api.routes import build_order_router

app = FastAPI(title="Microservicio Pedidos", version="1.0")

repo = OrderRepoMemory()
service = OrderService(repo)

app.include_router(build_order_router(service))

@app.get("/")
def root():
    return {"mensaje": "Microservicio Pedidos funcionando"}
