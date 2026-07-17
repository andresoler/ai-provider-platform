from django.db import models

class Vendor(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    status = models.CharField(max_length=50, default='pending') # pending, validated, rejected
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Document(models.Model):
    vendor = models.ForeignKey(Vendor, related_name='documents', on_delete=models.CASCADE)
    file = models.FileField(upload_to='documents/')
    document_type = models.CharField(max_length=100)
    status = models.CharField(max_length=50, default='uploaded') # uploaded, ocr_processed, ai_evaluated
    extracted_text = models.TextField(blank=True, null=True)
    ai_quality_score = models.IntegerField(blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.document_type} - {self.vendor.name}"
