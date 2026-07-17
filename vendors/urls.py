from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VendorViewSet, DocumentViewSet

router = DefaultRouter()
router.register(r'vendors', VendorViewSet)
router.register(r'documents', DocumentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
