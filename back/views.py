# core/views.py
# Purpose: Handle requests from the frontend 
# and decide what to do with them.

from rest_framework import viewsets
from .model import Report
from .serializer import ReportSerializer
from .nlp import analyze_severity, calculate_similarity

class ReportViewSet(viewsets.ModelViewSet):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer

    def perform_create(self, serializer):
        report = serializer.save()
        report.severity = analyze_severity(report.description)

        existing_reports = Report.objects.filter(status='open')
        for existing in existing_reports:
            if calculate_similarity(report.description, existing.description) > 0.7:
                existing.counter += 1
                existing.save()
                report.delete()  # optional: avoid duplicates
                return

        report.save()
