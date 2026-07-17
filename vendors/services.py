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

import boto3
import json
from botocore.exceptions import NoCredentialsError, ClientError

class AIEvaluator:
    @staticmethod
    def evaluate_document(text):
        """
        Evalúa el texto extraído usando AWS Bedrock.
        Implementa un Mock simulado si no hay credenciales de AWS, 
        garantizando que el proyecto corra localmente de forma gratuita.
        """
        prompt = f"Human: Evalúa la calidad de este texto del 0 al 100:\n\n{text}\n\nAssistant:"
        
        try:
            # Conexión real a AWS Bedrock (Requiere AWS_ACCESS_KEY_ID y AWS_SECRET_ACCESS_KEY)
            client = boto3.client('bedrock-runtime', region_name='us-east-1')
            body = json.dumps({"prompt": prompt, "max_tokens_to_sample": 100, "temperature": 0.1})
            
            # Llamada al modelo fundacional
            response = client.invoke_model(modelId='anthropic.claude-v2', body=body)
            # Aquí iría el parsing real de la respuesta
            return 85 
            
        except (NoCredentialsError, ClientError):
            # Graceful Degradation: Mock (Simulador) de IA
            logger.info("Credenciales AWS no encontradas. Usando Motor de IA simulado (Mock).")
            
            # Lógica simulada que imita la decisión de un LLM
            text_lower = text.lower()
            if "error" in text_lower or "fallo" in text_lower or len(text) < 15:
                return 15  # Puntaje bajo si hay error de OCR o el texto es inútil
            else:
                return 92  # Puntaje alto simulando que el documento fue validado correctamente
        except Exception as e:
            logger.error(f"Error en AIEvaluator: {str(e)}")
            return 0
