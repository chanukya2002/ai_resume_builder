from django.contrib import admin
from .models import GeneratedResume, ResumeGenerationRequest


class GeneratedResumeAdmin(admin.ModelAdmin):
    """Admin configuration for GeneratedResume"""
    list_display = ['user', 'template', 'status', 'created_at']
    list_filter = ['status', 'created_at', 'template']
    search_fields = ['user__username', 'template__name']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'template', 'status')
        }),
        ('Content', {
            'fields': ('original_latex', 'generated_latex', 'customizations')
        }),
        ('Error Information', {
            'fields': ('error_message',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )


class ResumeGenerationRequestAdmin(admin.ModelAdmin):
    """Admin configuration for ResumeGenerationRequest"""
    list_display = ['user', 'template', 'status', 'processing_time', 'created_at']
    list_filter = ['status', 'created_at', 'template']
    search_fields = ['user__username', 'template__name']
    readonly_fields = ['created_at', 'completed_at', 'processing_time']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'template', 'status')
        }),
        ('Request Details', {
            'fields': ('user_profile_data', 'customizations')
        }),
        ('AI Processing', {
            'fields': ('ai_prompt', 'ai_response', 'processing_time')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'completed_at')
        }),
    )


admin.site.register(GeneratedResume, GeneratedResumeAdmin)
admin.site.register(ResumeGenerationRequest, ResumeGenerationRequestAdmin) 