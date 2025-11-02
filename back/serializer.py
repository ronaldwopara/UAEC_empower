# The purpose of this script is to take in
# the user reports and convert it into a JSON. 
# It will be containing a summarized AI generated
# version of the human written report

# In this current version, it does NOT do 
# what it is supposed to but it will.

# core/serializers.py
from rest_framework import serializers
from .model import Report


class ReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = '__all__'