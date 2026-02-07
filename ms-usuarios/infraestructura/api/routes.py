from fastapi import APIRouter, HTTPException
from domain.user import User, UserCreate, UserUpdate
from application.services.user_service import UserService
from core.exceptions import NotFoundError, ConflictError

def build_user_router(service: UserService) -> APIRouter:
    router = APIRouter(prefix="/users", tags=["Users"])

    @router.post("", response_model=User, status_code=201)
    def create_user(payload: UserCreate):
        try:
            return service.create_user(payload)
        except ConflictError as e:
            raise HTTPException(status_code=409, detail=str(e))

    @router.get("", response_model=list[User])
    def list_users():
        return service.list_users()

    @router.get("/{idusuario}", response_model=User)
    def get_user(idusuario: int):
        try:
            return service.get_user(idusuario)
        except NotFoundError as e:
            raise HTTPException(status_code=404, detail=str(e))

    @router.put("/{idusuario}", response_model=User)
    def update_user(idusuario: int, payload: UserUpdate):
        try:
            return service.update_user(idusuario, payload)
        except NotFoundError as e:
            raise HTTPException(status_code=404, detail=str(e))

    @router.delete("/{idusuario}", status_code=204)
    def delete_user(idusuario: int):
        try:
            service.delete_user(idusuario)
        except NotFoundError as e:
            raise HTTPException(status_code=404, detail=str(e))
        return None

    return router
