# api/serializers.py

from rest_framework import serializers
from .models import HelpRequest

class HelpRequestSerializer(serializers.ModelSerializer):
    status = serializers.CharField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    
    category_display = serializers.CharField(source='get_category_display', read_only=True)

    class Meta:
        model = HelpRequest
        fields = (
            'id', 'title', 'description', 'category', 'category_display', 
            'status', 'contact_name', 'contact_phone', 'created_at'
        )