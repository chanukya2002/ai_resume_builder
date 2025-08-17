from rest_framework import serializers
from .models import ResumeTemplate, TemplatePlaceholder


class TemplatePlaceholderSerializer(serializers.ModelSerializer):
    """Serializer for template placeholders"""
    class Meta:
        model = TemplatePlaceholder
        fields = ['id', 'name', 'description', 'field_type', 'is_required']


class ResumeTemplateSerializer(serializers.ModelSerializer):
    """Serializer for resume templates"""
    placeholders = TemplatePlaceholderSerializer(many=True, read_only=True)
    
    class Meta:
        model = ResumeTemplate
        fields = [
            'id', 'name', 'description', 'category', 'latex_code', 
            'preview_image', 'is_active', 'placeholders', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class ResumeTemplateListSerializer(serializers.ModelSerializer):
    """Serializer for listing resume templates (without latex code)"""
    class Meta:
        model = ResumeTemplate
        fields = ['id', 'name', 'description', 'category', 'preview_image', 'is_active'] 