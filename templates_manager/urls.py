from django.urls import path
from .views import (
    ResumeTemplateListView, ResumeTemplateDetailView,
    ResumeTemplateAdminView, ResumeTemplateAdminDetailView,
    template_list_view, template_detail_view
)

app_name = 'templates_manager'

urlpatterns = [
    # Frontend URLs
    path('', template_list_view, name='template_list'),
    path('<int:pk>/', template_detail_view, name='template_detail'),
    
    # API URLs
    path('api/', ResumeTemplateListView.as_view(), name='api_template_list'),
    path('api/<int:pk>/', ResumeTemplateDetailView.as_view(), name='api_template_detail'),
    path('admin/', ResumeTemplateAdminView.as_view(), name='admin_template_list'),
    path('admin/<int:pk>/', ResumeTemplateAdminDetailView.as_view(), name='admin_template_detail'),
] 