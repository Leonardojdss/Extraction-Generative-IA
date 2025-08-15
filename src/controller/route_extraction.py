from fastapi import APIRouter, HTTPException, UploadFile, File
from src.usecase.extraction_usecase import ExtractionUseCase
import logging
import aiofiles
import tempfile
import os

logging.basicConfig(level=logging.INFO)

router = APIRouter()

@router.post("/invoice_extraction")
async def extract_invoice_data(
    file: UploadFile = File(...),
    ):
    try:
        if not file.content_type or file.content_type not in ['image/jpeg', 'image/jpg']:
            raise HTTPException(status_code=400, detail="Only JPG files are supported for invoice extraction")
        
        temp_dir = tempfile.gettempdir()
        temp_filename = f"temp_invoice_{file.filename}"
        tmp_file_path = os.path.join(temp_dir, temp_filename)
        
        async with aiofiles.open(tmp_file_path, 'wb') as tmp_file:
            content = await file.read()
            await tmp_file.write(content)
        
        try:
            extraction_use_case = ExtractionUseCase()
            
            result = extraction_use_case.extract_invoice_data(
                file_path_jpg=tmp_file_path
            )
            
            logging.info(f"Invoice extraction completed for file: {file.filename}")
            
            # Controller apenas formata a resposta HTTP
            return {
                "status": result["status"],
                "filename": file.filename,
                **result["data"]
            }
            
        finally:
            # Limpar arquivo temporário
            if os.path.exists(tmp_file_path):
                os.unlink(tmp_file_path)
                
    except Exception as e:
        logging.error(f"Error during invoice extraction: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing invoice: {str(e)}")

