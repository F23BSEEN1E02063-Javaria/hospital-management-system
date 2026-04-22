from rest_framework import serializers
from .models import Patient

class PatientSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Patient
        fields = ['id', 'username', 'age', 'phone', 'address', 'medical_history']