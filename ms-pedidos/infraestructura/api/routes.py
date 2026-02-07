from fastapi import APIRouter, HTTPException
from domain.order import Order, OrderCreate, OrderUpdate
from application.services.order_service import OrderService
from core.exceptions import NotFoundError

def build_order_router(service: OrderService) -> APIRouter:
    router = APIRouter(prefix="/orders", tags=["Orders"])

    @router.post("", response_model=Order, status_code=201)
    def create_order(payload: OrderCreate):
        return service.create_order(payload)

    @router.get("", response_model=list[Order])
    def list_orders():
        return service.list_orders()

    @router.get("/{idpedido}", response_model=Order)
    def get_order(idpedido: int):
        try:
            return service.get_order(idpedido)
        except NotFoundError as e:
            raise HTTPException(status_code=404, detail=str(e))

    @router.put("/{idpedido}", response_model=Order)
    def update_order(idpedido: int, payload: OrderUpdate):
        try:
            return service.update_order(idpedido, payload)
        except NotFoundError as e:
            raise HTTPException(status_code=404, detail=str(e))

    @router.delete("/{idpedido}", status_code=204)
    def delete_order(idpedido: int):
        try:
            service.delete_order(idpedido)
        except NotFoundError as e:
            raise HTTPException(status_code=404, detail=str(e))
        return None

    return router
