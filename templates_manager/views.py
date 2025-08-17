from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from django.shortcuts import get_object_or_404, render
from django.contrib.auth.decorators import login_required
from .models import ResumeTemplate
from .serializers import ResumeTemplateSerializer, ResumeTemplateListSerializer


# Frontend Views
@login_required
def template_list_view(request):
    """Frontend template list view"""
    templates = ResumeTemplate.objects.filter(is_active=True)
    context = {
        'templates': templates,
    }
    return render(request, 'templates_manager/template_list.html', context)


@login_required
def template_detail_view(request, pk):
    """Frontend template detail view"""
    template = get_object_or_404(ResumeTemplate, pk=pk, is_active=True)
    context = {
        'template': template,
    }
    return render(request, 'templates_manager/template_detail.html', context)


# API Views (existing)
class ResumeTemplateListView(generics.ListAPIView):
    """List all active resume templates"""
    permission_classes = [IsAuthenticated]
    serializer_class = ResumeTemplateListSerializer
    queryset = ResumeTemplate.objects.filter(is_active=True)


class ResumeTemplateDetailView(generics.RetrieveAPIView):
    """Get detailed information about a specific template"""
    permission_classes = [IsAuthenticated]
    serializer_class = ResumeTemplateSerializer
    queryset = ResumeTemplate.objects.filter(is_active=True)


class ResumeTemplateAdminView(generics.ListCreateAPIView):
    """Admin view for managing templates (create, list)"""
    permission_classes = [IsAdminUser]
    serializer_class = ResumeTemplateSerializer
    queryset = ResumeTemplate.objects.all()


class ResumeTemplateAdminDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Admin view for managing specific templates"""
    permission_classes = [IsAdminUser]
    serializer_class = ResumeTemplateSerializer
    queryset = ResumeTemplate.objects.all() 