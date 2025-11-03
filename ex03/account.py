from decimal import Decimal
from pydantic import BaseModel


class Account(BaseModel):
    name: str
    age: int
    email: str
    balance: Decimal
