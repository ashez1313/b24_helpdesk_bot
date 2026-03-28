from pydantic import BaseModel


class BotPropertiesDTO(BaseModel):
    name: str
    workPosition: str


class BotConfigDTO(BaseModel):
    code: str
    properties: BotPropertiesDTO
    type: str
    eventMode: str
    isSupportOpenline: bool
    isReactionsEnabled: bool
    backgroundId: str