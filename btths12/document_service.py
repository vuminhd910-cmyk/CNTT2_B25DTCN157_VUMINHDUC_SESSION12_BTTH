from sqlalchemy.orm import Session
from models import DocumentModel
from schemas import DocumentCreate

def get_all_documents(db: Session):
    return db.query(DocumentModel).all()

def create_document(db: Session, doc_data: DocumentCreate):
    db_document = DocumentModel(
        title=doc_data.title,
        subject=doc_data.subject,
        document_type=doc_data.document_type,
        file_url=doc_data.file_url
    )
    try:
        db.add(db_document)
        db.commit()
        db.refresh(db_document)
        return db_document
    except Exception as e:
        db.rollback()
        raise e

def delete_document_by_id(db: Session, document_id: int):
    db_document = db.query(DocumentModel).filter(DocumentModel.id == document_id).first()
    if not db_document:
        return None
    try:
        db.delete(db_document)
        db.commit()
        return True 
    except Exception as e:
        db.rollback()
        raise e