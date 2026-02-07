from domain.order import Order, OrderCreate, OrderUpdate
from application.ports.order_repository import OrderRepositoryPort

class OrderService:
    def __init__(self, repo: OrderRepositoryPort):
        self.repo = repo

    def create_order(self, data: OrderCreate) -> Order:
        return self.repo.create(data)

    def get_order(self, idpedido: int) -> Order:
        return self.repo.get_by_id(idpedido)

    def list_orders(self) -> list[Order]:
        return self.repo.list_all()

    def update_order(self, idpedido: int, data: OrderUpdate) -> Order:
        return self.repo.update(idpedido, data)

    def delete_order(self, idpedido: int) -> None:
        self.repo.delete(idpedido)
