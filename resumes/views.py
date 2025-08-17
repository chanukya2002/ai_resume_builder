from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import GeneratedResume, ResumeGenerationRequest
from .serializers import (
    ResumeGenerationRequestSerializer, GeneratedResumeSerializer,
    ResumeGenerationSerializer
)
from .services import GeminiResumeService
from templates_manager.models import ResumeTemplate
import os
import tempfile
import subprocess
from django.conf import settings


# Frontend Views
@login_required
def generate_resume_view(request):
    """Frontend resume generation view"""
    if request.method == 'POST':
        template_id = request.POST.get('template_id')
        customizations = request.POST.get('customizations', '')
        
        if not template_id:
            messages.error(request, 'Please select a template')
            return render(request, 'resumes/generate.html', {'templates': ResumeTemplate.objects.filter(is_active=True)})
        
        try:
            template = ResumeTemplate.objects.get(id=template_id, is_active=True)
            
            # Generate resume using AI service
            ai_service = GeminiResumeService()
            generated_resume = ai_service.generate_resume(
                user=request.user,
                template=template,
                customizations=customizations
            )
            
            messages.success(request, 'Resume generated successfully! You can download it from your dashboard.')
            return redirect('resumes:generated_list')
            
        except ResumeTemplate.DoesNotExist:
            messages.error(request, 'Template not found or not active')
        except Exception as e:
            messages.error(request, f'Failed to generate resume: {str(e)}')
    
    # Get selected template from query params
    selected_template_id = request.GET.get('template_id')
    
    context = {
        'templates': ResumeTemplate.objects.filter(is_active=True),
        'selected_template_id': selected_template_id,
    }
    return render(request, 'resumes/generate.html', context)


@login_required
def generated_resumes_view(request):
    """Frontend generated resumes list view"""
    resumes = GeneratedResume.objects.filter(user=request.user)
    context = {
        'resumes': resumes,
    }
    return render(request, 'resumes/generated_list.html', context)


# API Views (existing)
class ResumeGenerationView(APIView):
    """View for generating resumes using AI"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        serializer = ResumeGenerationSerializer(data=request.data)
        if serializer.is_valid():
            template_id = serializer.validated_data['template_id']
            customizations = serializer.validated_data.get('customizations', '')
            
            try:
                template = ResumeTemplate.objects.get(id=template_id, is_active=True)
                
                # Generate resume using AI service
                ai_service = GeminiResumeService()
                generated_resume = ai_service.generate_resume(
                    user=request.user,
                    template=template,
                    customizations=customizations
                )
                
                return Response({
                    'message': 'Resume generated successfully',
                    'resume_id': generated_resume.id,
                    'status': generated_resume.status
                }, status=status.HTTP_201_CREATED)
                
            except ResumeTemplate.DoesNotExist:
                return Response({
                    'error': 'Template not found or not active'
                }, status=status.HTTP_404_NOT_FOUND)
            except Exception as e:
                return Response({
                    'error': f'Failed to generate resume: {str(e)}'
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GeneratedResumeListView(generics.ListAPIView):
    """List all generated resumes for the current user"""
    permission_classes = [IsAuthenticated]
    serializer_class = GeneratedResumeSerializer
    
    def get_queryset(self):
        return GeneratedResume.objects.filter(user=self.request.user)


class GeneratedResumeDetailView(generics.RetrieveAPIView):
    """Get details of a specific generated resume"""
    permission_classes = [IsAuthenticated]
    serializer_class = GeneratedResumeSerializer
    
    def get_queryset(self):
        return GeneratedResume.objects.filter(user=self.request.user)


class ResumeGenerationRequestListView(generics.ListAPIView):
    """List all generation requests for the current user"""
    permission_classes = [IsAuthenticated]
    serializer_class = ResumeGenerationRequestSerializer
    
    def get_queryset(self):
        return ResumeGenerationRequest.objects.filter(user=self.request.user)


class DownloadResumeView(APIView):
    """Download generated resume as LaTeX file or PDF"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request, resume_id):
        resume = get_object_or_404(GeneratedResume, id=resume_id, user=request.user)
        format_type = request.GET.get('format', 'latex').lower()
        
        if resume.status != 'completed':
            return Response({
                'error': 'Resume generation not completed yet'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        if format_type == 'pdf':
            return self._download_pdf(resume)
        else:
            return self._download_latex(resume)
    
    def _download_latex(self, resume):
        """Download resume as LaTeX file"""
        response = HttpResponse(
            resume.generated_latex,
            content_type='application/x-tex'
        )
        response['Content-Disposition'] = f'attachment; filename="{resume.template.name}_resume.tex"'
        return response
    
    def _download_pdf(self, resume):
        """Generate and download resume as PDF"""
        try:
            # Create temporary directory for LaTeX compilation
            with tempfile.TemporaryDirectory() as temp_dir:
                # Create LaTeX file
                tex_file_path = os.path.join(temp_dir, 'resume.tex')
                with open(tex_file_path, 'w', encoding='utf-8') as f:
                    f.write(resume.generated_latex)
                
                # Compile LaTeX to PDF using pdflatex
                result = subprocess.run(
                    ['pdflatex', '-interaction=nonstopmode', '-output-directory', temp_dir, tex_file_path],
                    capture_output=True,
                    text=True,
                    cwd=temp_dir,
                    timeout=30
                )
                
                if result.returncode != 0:
                    # If pdflatex fails, try with xelatex (better Unicode support)
                    result = subprocess.run(
                        ['xelatex', '-interaction=nonstopmode', '-output-directory', temp_dir, tex_file_path],
                        capture_output=True,
                        text=True,
                        cwd=temp_dir,
                        timeout=30
                    )
                
                # Check if PDF was generated
                pdf_file_path = os.path.join(temp_dir, 'resume.pdf')
                if not os.path.exists(pdf_file_path):
                    return Response({
                        'error': 'Failed to generate PDF. LaTeX compilation error.',
                        'latex_log': result.stdout + result.stderr
                    }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
                
                # Read and serve PDF
                with open(pdf_file_path, 'rb') as f:
                    pdf_content = f.read()
                
                response = HttpResponse(pdf_content, content_type='application/pdf')
                response['Content-Disposition'] = f'attachment; filename="{resume.template.name}_resume.pdf"'
                return response
                
        except subprocess.TimeoutExpired:
            return Response({
                'error': 'PDF generation timed out. Please try again.'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        except FileNotFoundError:
            return Response({
                'error': 'LaTeX compiler (pdflatex/xelatex) not found. Please install LaTeX distribution.',
                'solution': 'Install MiKTeX (Windows), TeX Live (Linux/Mac), or MacTeX (Mac)'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        except Exception as e:
            return Response({
                'error': f'PDF generation failed: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR) 