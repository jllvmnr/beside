from rest_framework import viewsets
from .models import HelpRequest
from .serializers import HelpRequestSerializer

class HelpRequestViewSet(viewsets.ModelViewSet):
    queryset = HelpRequest.objects.all() 
    
    serializer_class = HelpRequestSerializer
    
    def perform_create(self, serializer):
        serializer.save(status='OPEN')