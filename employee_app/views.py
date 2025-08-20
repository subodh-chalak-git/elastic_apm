from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Employee
from .serializers import EmployeeSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.

import logging
logger = logging.getLogger('Elastic APM Demo Logger')

class EmployeeViewSet(ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def list(self, request, *args, **kwargs):
        logger.info("Fetching all employees")
        return super().list(request, *args, **kwargs)

    def retrieve(self, request, *args, **kwargs):
        emp_id = kwargs.get("pk")
        logger.info(f"Fetching employee with ID={emp_id}")
        return super().retrieve(request, *args, **kwargs)

    def create(self, request, *args, **kwargs):
        print(f"Creating employee with data={request.data}")
        return super().create(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        emp_id = kwargs.get("pk")
        logger.info(f"Updating employee ID={emp_id} with data={request.data}")
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        emp_id = kwargs.get("pk")
        logger.warning(f"Deleting employee ID={emp_id}")
        return super().destroy(request, *args, **kwargs)


class HelloAPIView(APIView):
    def get(self, request):
        print(f"SELF: {self}, {dir(self)}")
        print(f"GET request: {request}, {dir(request)}")
        return Response(data={"message": "hello world"}, status=status.HTTP_200_OK)

    def post(self, request):
        print(f"SELF: {self}, {dir(self)}")
        print("\n\n")
        print(f"GET request: {self.request.data}")
        return Response(data={"data": request.data}, status=status.HTTP_201_CREATED)
