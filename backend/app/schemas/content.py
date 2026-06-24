from pydantic import BaseModel

class ContentRequest(BaseModel):
    content_type: str
    topic: str
    keywords: str | None = None
    tone: str
    word_count: int


class ContentResponse(BaseModel):
    generated_content: str


class HistoryResponse(BaseModel):
    id: int
    content_type: str
    topic: str
    generated_content: str

    class Config:
        from_attributes = True