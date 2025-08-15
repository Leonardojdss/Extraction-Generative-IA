from src.service.base64.jpgtobase64_service import JpgToBase64
from src.service.completion.completion_factory import CompletionFactory
from src.domain.entities.Invoice import Invoice
import json
import logging

class ExtractionUseCase:

    @staticmethod
    def converte_jpg_to_base64(jpg_path: str):
        jpg_to_base64 = JpgToBase64().to_base64(jpg_path)
        return jpg_to_base64
    
    
    def extract_text_from_image(self, type: str, prompt: str, base64: str) -> str:
        extraction = CompletionFactory.create_completion(type).completion(prompt, base64)
        return extraction

    def semantic_analysis(self, type: str, prompt: str, extracted_text: str) -> str:
        full_prompt = f"{prompt}\n\nTexto extraído do documento:\n{extracted_text}"
        analysis = CompletionFactory.create_completion(type).completion(full_prompt)
        return analysis

    def extract_invoice_data(self, file_path_jpg: str) -> dict:
        """
        Extrai dados de uma invoice convertendo para base64 e retorna uma entidade Invoice estruturada.
        Esta é a lógica de negócio para extração de invoices.
        """
        try:
            with open("src/prompt/ocr_prompt.txt", 'r') as f:
                prompt_ocr = f.read()

            with open("src/prompt/semantic_analysis.txt", 'r') as f:
                prompt_semantic = f.read()
            base64_content = self.converte_jpg_to_base64(file_path_jpg)
            
            extracted_data_ocr = self.extract_text_from_image(
                type="vision",
                prompt=prompt_ocr,
                base64=base64_content
            )

            semantic_analyze = self.semantic_analysis(
                type="text",
                prompt=prompt_semantic,
                extracted_text=extracted_data_ocr
            )

            try:
                invoice_data = json.loads(semantic_analyze)

                invoice = Invoice(
                    vendor_name=invoice_data.get('vendor_name', ''),
                    total=float(invoice_data.get('total', 0.0)),
                    date=invoice_data.get('date', '')
                )
                
                return {
                    "status": "success",
                    "data": {
                        "invoice_data": invoice.invoice(),
                        "raw_extracted_data": extracted_data_ocr
                    }
                }
                
            except (json.JSONDecodeError, ValueError, KeyError) as parse_error:
                logging.warning(f"Failed to parse extracted data as structured invoice: {parse_error}")
                
                return {
                    "status": "partial_success", 
                    "data": {
                        "message": "Data extracted but couldn't parse as structured invoice",
                        "raw_extracted_data": extracted_data_ocr
                    }
                }
                
        except Exception as e:
            logging.error(f"Error in invoice extraction use case: {str(e)}")
            raise e
