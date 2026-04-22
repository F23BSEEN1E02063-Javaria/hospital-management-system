from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Doctor
        fields = [
            'id',
            'username',
            'email',
            'specialization',
            'phone',
            'experience_years',
            'available_from',
            'available_to'
        ]