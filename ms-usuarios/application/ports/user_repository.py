from abc import ABC, abstractmethod
from domain.user import User, UserCreate, UserUpdate

class UserRepositoryPort(ABC):

    @abstractmethod
    def create(self, data: UserCreate) -> User:
        pass

    @abstractmethod
    def get_by_id(self, idusuario: int) -> User:
        pass

    @abstractmethod
    def list_all(self) -> list[User]:
        pass

    @abstractmethod
    def update(self, idusuario: int, data: UserUpdate) -> User:
        pass

    @abstractmethod
    def delete(self, idusuario: int) -> None:
        pass
