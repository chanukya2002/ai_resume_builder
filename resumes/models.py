from django.db import models
from django.conf import settings
from templates_manager.models import ResumeTemplate


class GeneratedResume(models.Model):
    """Model for storing generated resumes"""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='generated_resumes')
    template = models.ForeignKey(ResumeTemplate, on_delete=models.CASCADE)
    original_latex = models.TextField(help_text="Original LaTeX template code")
    generated_latex = models.TextField(help_text="Generated LaTeX code with user data")
    customizations = models.TextField(blank=True, null=True, help_text="User customization requests")
    status = models.CharField(max_length=20, choices=[
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ], default='processing')
    error_message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.template.name} ({self.status})"
    
    class Meta:
        ordering = ['-created_at']


class ResumeGenerationRequest(models.Model):
    """Model for tracking resume generation requests"""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='generation_requests')
    template = models.ForeignKey(ResumeTemplate, on_delete=models.CASCADE)
    user_profile_data = models.JSONField(help_text="User profile data used for generation")
    customizations = models.TextField(blank=True, null=True, help_text="User customization requests")
    ai_prompt = models.TextField(help_text="AI prompt sent to Gemini")
    ai_response = models.TextField(blank=True, null=True, help_text="AI response from Gemini")
    processing_time = models.FloatField(blank=True, null=True, help_text="Processing time in seconds")
    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ], default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.template.name} ({self.status})"
    
    class Meta:
        ordering = ['-created_at'] 