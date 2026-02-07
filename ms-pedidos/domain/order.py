from pydantic import BaseModel

class Order(BaseModel):
    idpedido: int
    idusuario: int
    detalle: str

class OrderCreate(BaseModel):
    idusuario: int
    detalle: str

class OrderUpdate(BaseModel):
    idusuario: int | None = None
    detalle: str | None = None
