import pytesseract
from PIL import Image
import logging
import os

logger = logging.getLogger(__name__)

class DocumentProcessor:
    @staticmethod
    def extract_text_from_file(file_path):
        """
        Intenta extraer texto de una imagen utilizando pytesseract.
        Implementa fallback (Graceful Degradation) si Tesseract no está instalado.
        """
        if not os.path.exists(file_path):
            return "[Error] El archivo no existe físicamente."
            
        try:
            # 1. Abrimos la imagen
            img = Image.open(file_path)
            
            # 2. Extraemos el texto usando OCR real
            text = pytesseract.image_to_string(img)
            
            if not text.strip():
                return "[OCR] Archivo procesado pero no se encontró texto legible."
                
            return text.strip()
            
        except pytesseract.TesseractNotFoundError:
            # Graceful Degradation: Fallback si Tesseract no está en el PATH
            logger.warning("Tesseract no está instalado. Usando fallback de OCR simulado.")
            return "[Mocked OCR] Texto extraído simulado. Instala tesseract-ocr en tu sistema para habilitar la extracción real en desarrollo."
        except Exception as e:
            # Fallback para errores de lectura (e.g. subieron un PDF sin pdf2image, o un formato inválido)
            logger.error(f"Error procesando documento: {str(e)}")
            return f"[Mocked OCR Fallback] Fallo al procesar. (Motivo: {str(e)})"
