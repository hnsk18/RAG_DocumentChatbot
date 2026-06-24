"""Upload and process PDF documents."""

from fastapi import APIRouter, UploadFile, File, HTTPException

from models.schemas import UploadResponse
from utils.document_processor import save_upload_file, process_document

router = APIRouter()


@router.post("/upload", response_model=UploadResponse)
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    file_bytes = await file.read()
    doc_id, pdf_path = save_upload_file(file_bytes, file.filename)

    try:
        process_document(doc_id, pdf_path, file.filename)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")

    return UploadResponse(
        doc_id=doc_id,
        filename=file.filename,
        message="Document uploaded and processed successfully",
    )
