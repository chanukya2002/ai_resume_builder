from rest_framework import serializers
from .models import GeneratedResume, ResumeGenerationRequest
from templates_manager.serializers import ResumeTemplateSerializer


class ResumeGenerationRequestSerializer(serializers.ModelSerializer):
    """Serializer for resume generation requests"""
    template = ResumeTemplateSerializer(read_only=True)
    template_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = ResumeGenerationRequest
        fields = [
            'id', 'template', 'template_id', 'customizations', 'status',
            'processing_time', 'created_at', 'completed_at'
        ]
        read_only_fields = ['id', 'status', 'processing_time', 'created_at', 'completed_at']


class GeneratedResumeSerializer(serializers.ModelSerializer):
    """Serializer for generated resumes"""
    template = ResumeTemplateSerializer(read_only=True)
    
    class Meta:
        model = GeneratedResume
        fields = [
            'id', 'template', 'original_latex', 'generated_latex',
            'customizations', 'status', 'error_message', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'original_latex', 'generated_latex', 'status', 'error_message', 'created_at', 'updated_at']


class ResumeGenerationSerializer(serializers.Serializer):
    """Serializer for initiating resume generation"""
    template_id = serializers.IntegerField()
    customizations = serializers.CharField(required=False, allow_blank=True)
    
    def validate_template_id(self, value):
        from templates_manager.models import ResumeTemplate
        try:
            ResumeTemplate.objects.get(id=value, is_active=True)
        except ResumeTemplate.DoesNotExist:
            raise serializers.ValidationError("Template not found or not active")
        return value 