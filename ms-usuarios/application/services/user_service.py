from domain.user import User, UserCreate, UserUpdate
from application.ports.user_repository import UserRepositoryPort
from core.exceptions import NotFoundError, ConflictError

class UserService:
    def __init__(self, repo: UserRepositoryPort):
        self.repo = repo

    def create_user(self, data: UserCreate) -> User:
        return self.repo.create(data)

    def get_user(self, idusuario: int) -> User:
        return self.repo.get_by_id(idusuario)

    def list_users(self) -> list[User]:
        return self.repo.list_all()

    def update_user(self, idusuario: int, data: UserUpdate) -> User:
        return self.repo.update(idusuario, data)

    def delete_user(self, idusuario: int) -> None:
        self.repo.delete(idusuario)
