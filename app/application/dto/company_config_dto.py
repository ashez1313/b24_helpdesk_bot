from pydantic import BaseModel


class CompanyConfigDTO(BaseModel):
    id: int
    chatId: int