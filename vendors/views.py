from rest_framework import viewsets
from .models import Vendor, Document
from .serializers import VendorSerializer, DocumentSerializer
from .services import DocumentProcessor, AIEvaluator

class VendorViewSet(viewsets.ModelViewSet):
    queryset = Vendor.objects.all()
    serializer_class = VendorSerializer

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

    def perform_create(self, serializer):
        # 1. Guardar el archivo inicial
        document = serializer.save(status='ocr_processing')
        
        # 2. Ejecutar OCR (En producción usaríamos Celery)
        if document.file:
            extracted = DocumentProcessor.extract_text_from_file(document.file.path)
            document.extracted_text = extracted
            document.status = 'ocr_processed'
            
            # 3. Evaluación con IA
            score = AIEvaluator.evaluate_document(extracted)
            document.ai_quality_score = score
            document.status = 'ai_evaluated'
            
            # 4. Automatización: Validar proveedor si el score es alto
            if score >= 70:
                vendor = document.vendor
                vendor.status = 'validated'
                vendor.save()
                
            document.save()
