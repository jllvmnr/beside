from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import HelpRequestViewSet

router = DefaultRouter()
router.register(r'requests', HelpRequestViewSet) 

urlpatterns = [
    path('', include(router.urls)),
]