from rest_framework import serializers
from employee_app.models import Employee


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = (
            'id',
            'first_name',
            'last_name',
            'email'
        )
        read_only_fields = (
            'id',
        )


