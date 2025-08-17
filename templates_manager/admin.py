from django.contrib import admin
from .models import ResumeTemplate, TemplatePlaceholder


class TemplatePlaceholderInline(admin.TabularInline):
    """Inline admin for template placeholders"""
    model = TemplatePlaceholder
    extra = 1


class ResumeTemplateAdmin(admin.ModelAdmin):
    """Admin configuration for ResumeTemplate"""
    list_display = ['name', 'category', 'is_active', 'created_at']
    list_filter = ['category', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [TemplatePlaceholderInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'category', 'is_active')
        }),
        ('Template Content', {
            'fields': ('latex_code', 'preview_image')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )


class TemplatePlaceholderAdmin(admin.ModelAdmin):
    """Admin configuration for TemplatePlaceholder"""
    list_display = ['name', 'template', 'field_type', 'is_required']
    list_filter = ['field_type', 'is_required', 'template']
    search_fields = ['name', 'description', 'template__name']


admin.site.register(ResumeTemplate, ResumeTemplateAdmin)
admin.site.register(TemplatePlaceholder, TemplatePlaceholderAdmin) 