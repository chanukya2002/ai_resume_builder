from django.urls import path
from .views import (
    ResumeGenerationView, GeneratedResumeListView, GeneratedResumeDetailView,
    ResumeGenerationRequestListView, DownloadResumeView,
    generate_resume_view, generated_resumes_view
)

app_name = 'resumes'

urlpatterns = [
    # Frontend URLs
    path('generate/', generate_resume_view, name='generate'),
    path('generated/', generated_resumes_view, name='generated_list'),
    path('download/<int:resume_id>/', DownloadResumeView.as_view(), name='download'),
    
    # API URLs
    path('api/generate/', ResumeGenerationView.as_view(), name='api_generate'),
    path('api/generated/', GeneratedResumeListView.as_view(), name='api_generated_list'),
    path('api/generated/<int:pk>/', GeneratedResumeDetailView.as_view(), name='api_generated_detail'),
    path('api/requests/', ResumeGenerationRequestListView.as_view(), name='api_requests_list'),
    path('api/download/<int:resume_id>/', DownloadResumeView.as_view(), name='api_download'),
] 