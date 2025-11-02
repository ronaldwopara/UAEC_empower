# core/urls.py
# Purpose: Define the routes/endpoints 
# that the frontend can call.

from django.urls import path, include
from rest_framework import routers
from .views import ReportViewSet

router = routers.DefaultRouter()
router.register(r'reports', ReportViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
