from domain.user import User, UserCreate, UserUpdate
from application.ports.user_repository import UserRepositoryPort
from core.exceptions import NotFoundError, ConflictError

class UserRepoMemory(UserRepositoryPort):
    def __init__(self):
        self.db: dict[int, User] = {}
        self.seq = 1

    def create(self, data: UserCreate) -> User:
        # evitar emails duplicados
        for u in self.db.values():
            if u.email == data.email:
                raise ConflictError("El email ya existe")

        user = User(
            idusuario=self.seq,
            nombre=data.nombre,
            email=data.email
        )
        self.db[self.seq] = user
        self.seq += 1
        return user

    def get_by_id(self, idusuario: int) -> User:
        if idusuario not in self.db:
            raise NotFoundError("Usuario no encontrado")
        return self.db[idusuario]

    def list_all(self) -> list[User]:
        return list(self.db.values())

    def update(self, idusuario: int, data: UserUpdate) -> User:
        user = self.get_by_id(idusuario)
        updated = user.model_copy(update=data.model_dump(exclude_none=True))
        self.db[idusuario] = updated
        return updated

    def delete(self, idusuario: int) -> None:
        if idusuario not in self.db:
            raise NotFoundError("Usuario no encontrado")
        del self.db[idusuario]
