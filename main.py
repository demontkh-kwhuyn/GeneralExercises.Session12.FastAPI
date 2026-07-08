from fastapi import FastAPI
from schemas import DocumentUpdate
from services import update_document_service, delete_document_service

app = FastAPI()

#  Cập nhật tài liệu học tập
@app.put("/documents/{document_id}")
def update_document(document_id: int, payload: DocumentUpdate):
    return update_document_service(document_id, payload)

# óa tài liệu học tập
@app.delete("/documents/{document_id}")
def delete_document(document_id: int):
    return delete_document_service(document_id)