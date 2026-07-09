from pydantic import BaseModel, Field

class DocumentCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, description="Tên tài liệu")
    subject: str = Field(..., min_length=1, max_length=100, description="Tên môn học")
    document_type: str = Field(..., min_length=1, max_length=50, description="Loại tài liệu (Slide, Lab, Video...)")
    file_url: str = Field(..., min_length=1, max_length=500, description="Đường dẫn tài liệu")

class DocumentResponse(BaseModel):
    id: int
    title: str
    subject: str
    document_type: str
    file_url: str

    