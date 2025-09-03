# assignments/serializers.py
from rest_framework import serializers
from .models import assignments

class AssignmentSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source="created_by.id")  # NEW

    class Meta:
        model = assignments
        fields = "__all__"

class AssignmentSerializerCustom(serializers.ModelSerializer):
    class Meta:
        model = assignments
        fields = ["title", "overdue"]
