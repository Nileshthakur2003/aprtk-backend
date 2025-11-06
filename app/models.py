from pydantic import BaseModel

class TrackRequest(BaseModel):
    url: str

class PriceResponse(BaseModel):
    title: str
    current_price: float
    history: list[float]