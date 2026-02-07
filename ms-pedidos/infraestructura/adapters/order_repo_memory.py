from domain.order import Order, OrderCreate, OrderUpdate
from application.ports.order_repository import OrderRepositoryPort
from core.exceptions import NotFoundError

class OrderRepoMemory(OrderRepositoryPort):
    def __init__(self):
        self.db: dict[int, Order] = {}
        self.seq = 1

    def create(self, data: OrderCreate) -> Order:
        order = Order(
            idpedido=self.seq,
            idusuario=data.idusuario,
            detalle=data.detalle
        )
        self.db[self.seq] = order
        self.seq += 1
        return order

    def get_by_id(self, idpedido: int) -> Order:
        if idpedido not in self.db:
            raise NotFoundError("Pedido no encontrado")
        return self.db[idpedido]

    def list_all(self) -> list[Order]:
        return list(self.db.values())

    def update(self, idpedido: int, data: OrderUpdate) -> Order:
        order = self.get_by_id(idpedido)
        updated = order.model_copy(update=data.model_dump(exclude_none=True))
        self.db[idpedido] = updated
        return updated

    def delete(self, idpedido: int) -> None:
        if idpedido not in self.db:
            raise NotFoundError("Pedido no encontrado")
        del self.db[idpedido]
