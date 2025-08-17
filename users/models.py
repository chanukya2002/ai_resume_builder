from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """Custom user model with additional fields"""
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)
    github = models.URLField(blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    
    # USERNAME_FIELD is already 'username' in AbstractUser, no need to override
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']
    
    def __str__(self):
        return self.username


class UserProfile(models.Model):
    """User profile model containing resume details"""
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='profile')
    
    # Personal Information
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField()
    linkedin = models.URLField(blank=True, null=True)
    github = models.URLField(blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    
    # Professional Summary
    summary = models.TextField(blank=True, null=True)
    
    # Experience
    experience = models.JSONField(default=list)  # List of experience objects
    
    # Education
    education = models.JSONField(default=list)  # List of education objects
    
    # Skills
    skills = models.JSONField(default=list)  # List of skill objects
    
    # Projects
    projects = models.JSONField(default=list)  # List of project objects
    
    # Certifications
    certifications = models.JSONField(default=list)  # List of certification objects
    
    # Achievements
    achievements = models.JSONField(default=list)  # List of achievement objects
    
    # Additional Information
    languages = models.JSONField(default=list)  # List of language objects
    interests = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
    
    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles" 