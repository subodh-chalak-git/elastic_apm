from rest_framework import routers
from .views import EmployeeViewSet, HelloAPIView
from django.urls import path, include

router = routers.DefaultRouter()
router.register(f'employee', EmployeeViewSet, basename='employees')

urlpatterns = [
    path('', include(router.urls)),
    path('hello/', HelloAPIView.as_view(), name='hello')
]

