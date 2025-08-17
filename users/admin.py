from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, UserProfile


class CustomUserAdmin(UserAdmin):
    """Admin configuration for CustomUser"""
    model = CustomUser
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active']
    list_filter = ['is_staff', 'is_active', 'date_joined']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    ordering = ['username']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('phone', 'linkedin', 'github', 'website')}),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Info', {'fields': ('phone', 'linkedin', 'github', 'website')}),
    )


class UserProfileAdmin(admin.ModelAdmin):
    """Admin configuration for UserProfile"""
    list_display = ['user', 'full_name', 'email', 'location', 'created_at']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['user__username', 'full_name', 'email']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('User', {'fields': ('user',)}),
        ('Personal Information', {
            'fields': ('full_name', 'phone', 'email', 'linkedin', 'github', 'website', 'location')
        }),
        ('Professional Information', {
            'fields': ('summary', 'experience', 'education', 'skills', 'projects', 
                      'certifications', 'achievements', 'languages', 'interests')
        }),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(UserProfile, UserProfileAdmin) 