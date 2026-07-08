from fastapi import HTTPException, status
from database import documents_db
from schemas import DocumentUpdate

def update_document_service(document_id: int, payload: DocumentUpdate):
    if document_id not in documents_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tài liệu học tập không tồn tại"
        )
    documents_db[document_id]['title'] = payload.title
    documents_db[document_id]['link'] = payload.link
    documents_db[document_id]['category'] = payload.category
    return {
        'message': 'Cập nhật tài liệu học tập thành công',
        'data': documents_db[document_id]
    }

def delete_document_service(document_id: int):
   
    if document_id not in documents_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Tài liệu học tập không tồn tại'
        )
    
    deleted_data = dict(documents_db[document_id]) 
    

    del documents_db[document_id]
    
    
    return {
        'message': "Xóa tài liệu học tập thành công",
        'data': deleted_data
    }