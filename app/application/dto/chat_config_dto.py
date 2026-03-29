from pydantic import BaseModel, field_validator
from typing import Optional


class ChatConfigDTO(BaseModel):
    type: str # collab|admin
    company_id: Optional[int] = None
    dialog_id: str

    @field_validator("type")
    @classmethod
    def validate_type(cls, v: str):
        if v not in ("collab", "admin"):
            raise ValueError("type must be 'collab' or 'admin'")
        return v