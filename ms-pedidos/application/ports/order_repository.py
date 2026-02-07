from abc import ABC, abstractmethod
from domain.order import Order, OrderCreate, OrderUpdate

class OrderRepositoryPort(ABC):

    @abstractmethod
    def create(self, data: OrderCreate) -> Order:
        pass

    @abstractmethod
    def get_by_id(self, idpedido: int) -> Order:
        pass

    @abstractmethod
    def list_all(self) -> list[Order]:
        pass

    @abstractmethod
    def update(self, idpedido: int, data: OrderUpdate) -> Order:
        pass

    @abstractmethod
    def delete(self, idpedido: int) -> None:
        pass
