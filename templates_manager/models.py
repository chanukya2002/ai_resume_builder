from django.db import models


class ResumeTemplate(models.Model):
    """Model for storing LaTeX resume templates"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=[
        ('modern', 'Modern'),
        ('classic', 'Classic'),
        ('creative', 'Creative'),
        ('minimal', 'Minimal'),
        ('professional', 'Professional'),
    ])
    latex_code = models.TextField(help_text="LaTeX template code with placeholders")
    preview_image = models.ImageField(upload_to='template_previews/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']


class TemplatePlaceholder(models.Model):
    """Model for defining placeholders in templates"""
    template = models.ForeignKey(ResumeTemplate, on_delete=models.CASCADE, related_name='placeholders')
    name = models.CharField(max_length=100, help_text="Placeholder name (e.g., {{full_name}})")
    description = models.TextField(help_text="Description of what this placeholder represents")
    field_type = models.CharField(max_length=50, choices=[
        ('text', 'Text'),
        ('list', 'List'),
        ('date', 'Date'),
        ('url', 'URL'),
        ('email', 'Email'),
    ])
    is_required = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.template.name} - {self.name}"
    
    class Meta:
        unique_together = ['template', 'name'] 