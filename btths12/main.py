from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import engine, Base, get_db
import schemas
import document_service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Learning Document Management API", version="1.0.0")

@app.get(
    "/documents", 
    response_model=List[schemas.DocumentResponse], 
    status_code=status.HTTP_200_OK
)
def get_documents_list(db: Session = Depends(get_db)):
    return document_service.get_all_documents(db)

@app.post(
    "/documents", 
    response_model=schemas.DocumentResponse, 
    status_code=status.HTTP_201_CREATED
)
def add_new_document(doc_input: schemas.DocumentCreate, db: Session = Depends(get_db)):
    return document_service.create_document(db=db, doc_data=doc_input)

@app.delete(
    "/documents/{document_id}", 
    status_code=status.HTTP_200_OK
)
def delete_document(document_id: int, db: Session = Depends(get_db)):
    success = document_service.delete_document_by_id(db=db, document_id=document_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tài liệu học tập có ID {document_id} không tồn tại trên hệ thống"
        )
    return {"message": "Xóa tài liệu học tập thành công"} 