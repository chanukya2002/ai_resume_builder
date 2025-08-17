from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import login, logout, authenticate
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from .models import CustomUser, UserProfile
from .serializers import (
    UserRegistrationSerializer, UserLoginSerializer, 
    UserProfileSerializer, UserSerializer
)


# Frontend Views
def register_page(request):
    """Frontend registration page"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        
        if password != password_confirm:
            messages.error(request, "Passwords don't match!")
            return render(request, 'users/register.html')
        
        try:
            user = CustomUser.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )
            
            # Create user profile
            UserProfile.objects.create(
                user=user,
                full_name=f"{first_name} {last_name}".strip(),
                email=email
            )
            
            messages.success(request, "Registration successful! Please login.")
            return redirect('users:login_page')
            
        except Exception as e:
            messages.error(request, f"Registration failed: {str(e)}")
    
    return render(request, 'users/register.html')


def login_page(request):
    """Frontend login page"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('users:dashboard')
        else:
            messages.error(request, "Invalid credentials!")
    
    return render(request, 'users/login.html')


@login_required
def logout_page(request):
    """Frontend logout page"""
    logout(request)
    messages.success(request, "Logout successful!")
    return redirect('home')


@login_required
def dashboard(request):
    """User dashboard page"""
    user = request.user
    try:
        profile = user.profile
    except UserProfile.DoesNotExist:
        profile = None
    
    context = {
        'user': user,
        'profile': profile,
    }
    return render(request, 'users/dashboard.html', context)


@login_required
def complete_profile(request):
    """Complete profile page"""
    user = request.user
    try:
        profile = user.profile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(
            user=user,
            full_name=f"{user.first_name} {user.last_name}".strip(),
            email=user.email
        )
    
    if request.method == 'POST':
        # Update profile fields
        profile.full_name = request.POST.get('full_name', profile.full_name)
        profile.phone = request.POST.get('phone', profile.phone)
        profile.email = request.POST.get('email', profile.email)
        profile.linkedin = request.POST.get('linkedin', profile.linkedin)
        profile.github = request.POST.get('github', profile.github)
        profile.website = request.POST.get('website', profile.website)
        profile.location = request.POST.get('location', profile.location)
        profile.summary = request.POST.get('summary', profile.summary)
        
        # Handle JSON fields
        try:
            # Experience
            experience_data = []
            exp_companies = request.POST.getlist('exp_company[]')
            exp_titles = request.POST.getlist('exp_title[]')
            exp_dates = request.POST.getlist('exp_dates[]')
            exp_locations = request.POST.getlist('exp_location[]')
            exp_bullets = request.POST.getlist('exp_bullets[]')
            
            for i in range(len(exp_companies)):
                if exp_companies[i].strip():
                    experience_data.append({
                        'company': exp_companies[i],
                        'title': exp_titles[i] if i < len(exp_titles) else '',
                        'start_date': exp_dates[i] if i < len(exp_dates) else '',
                        'end_date': '',
                        'location': exp_locations[i] if i < len(exp_locations) else '',
                        'bullets': [exp_bullets[i]] if i < len(exp_bullets) and exp_bullets[i].strip() else []
                    })
            profile.experience = experience_data
            
            # Education
            education_data = []
            edu_institutions = request.POST.getlist('edu_institution[]')
            edu_degrees = request.POST.getlist('edu_degree[]')
            edu_dates = request.POST.getlist('edu_date[]')
            edu_majors = request.POST.getlist('edu_major[]')
            edu_gpas = request.POST.getlist('edu_gpa[]')
            
            for i in range(len(edu_institutions)):
                if edu_institutions[i].strip():
                    education_data.append({
                        'institution': edu_institutions[i],
                        'degree': edu_degrees[i] if i < len(edu_degrees) else '',
                        'graduation_date': edu_dates[i] if i < len(edu_dates) else '',
                        'major': edu_majors[i] if i < len(edu_majors) else '',
                        'gpa': edu_gpas[i] if i < len(edu_gpas) else ''
                    })
            profile.education = education_data
            
            # Skills
            skills_data = []
            skill_categories = request.POST.getlist('skill_category[]')
            skill_lists = request.POST.getlist('skill_list[]')
            
            for i in range(len(skill_categories)):
                if skill_categories[i].strip():
                    skills_data.append({
                        'category': skill_categories[i],
                        'skills': skill_lists[i] if i < len(skill_lists) else ''
                    })
            profile.skills = skills_data
            
            # Projects
            projects_data = []
            proj_names = request.POST.getlist('proj_name[]')
            proj_descriptions = request.POST.getlist('proj_description[]')
            proj_urls = request.POST.getlist('proj_url[]')
            proj_technologies = request.POST.getlist('proj_technologies[]')
            
            for i in range(len(proj_names)):
                if proj_names[i].strip():
                    projects_data.append({
                        'name': proj_names[i],
                        'description': proj_descriptions[i] if i < len(proj_descriptions) else '',
                        'url': proj_urls[i] if i < len(proj_urls) else '',
                        'technologies': proj_technologies[i] if i < len(proj_technologies) else ''
                    })
            profile.projects = projects_data
            
        except Exception as e:
            messages.error(request, f"Error processing form data: {str(e)}")
        
        profile.save()
        messages.success(request, "Profile updated successfully!")
        return redirect('users:dashboard')
    
    context = {
        'profile': profile,
    }
    return render(request, 'users/complete_profile.html', context)


# API Views (existing)
class UserRegistrationView(APIView):
    """User registration view"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            # Create user profile
            UserProfile.objects.create(
                user=user,
                full_name=f"{user.first_name} {user.last_name}".strip(),
                email=user.email
            )
            return Response({
                'message': 'User registered successfully',
                'user_id': user.id
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserLoginView(APIView):
    """User login view"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            login(request, user)
            return Response({
                'message': 'Login successful',
                'user_id': user.id,
                'username': user.username
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserLogoutView(APIView):
    """User logout view"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        logout(request)
        return Response({'message': 'Logout successful'}, status=status.HTTP_200_OK)


class UserProfileView(generics.RetrieveUpdateAPIView):
    """User profile view for retrieving and updating profile"""
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        return get_object_or_404(UserProfile, user=self.request.user)
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        if getattr(instance, '_prefetched_objects_cache', None):
            instance._prefetched_objects_cache = {}
        
        return Response(serializer.data)


class CurrentUserView(APIView):
    """Get current user information"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def check_auth(request):
    """Check if user is authenticated"""
    return Response({'authenticated': True, 'user_id': request.user.id}) 