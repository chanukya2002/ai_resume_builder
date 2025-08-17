import google.generativeai as genai
from django.conf import settings
import time
import json
from datetime import datetime
from .models import ResumeGenerationRequest, GeneratedResume
from users.models import UserProfile


class GeminiResumeService:
    """Service for generating resumes using Gemini AI"""
    
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(settings.GEMINI_MODEL)
    
    def generate_resume(self, user, template, customizations=None):
        """Generate a resume using Gemini AI"""
        try:
            # Get user profile data
            profile = UserProfile.objects.get(user=user)
            
            # Create generation request
            generation_request = ResumeGenerationRequest.objects.create(
                user=user,
                template=template,
                user_profile_data=self._serialize_profile(profile),
                customizations=customizations
            )
            
            # Prepare AI prompt
            prompt = self._create_prompt(template, profile, customizations)
            generation_request.ai_prompt = prompt
            generation_request.save()
            
            # Update status to processing
            generation_request.status = 'processing'
            generation_request.save()
            
            start_time = time.time()
            
            # Generate response from Gemini
            response = self.model.generate_content(prompt)
            generated_latex = response.text
            
            # Calculate processing time
            processing_time = time.time() - start_time
            
            # Update generation request
            generation_request.ai_response = generated_latex
            generation_request.processing_time = processing_time
            generation_request.status = 'completed'
            generation_request.completed_at = datetime.now()
            generation_request.save()
            
            # Create generated resume
            generated_resume = GeneratedResume.objects.create(
                user=user,
                template=template,
                original_latex=template.latex_code,
                generated_latex=generated_latex,
                customizations=customizations,
                status='completed'
            )
            
            return generated_resume
            
        except Exception as e:
            # Handle errors
            if 'generation_request' in locals():
                generation_request.status = 'failed'
                generation_request.error_message = str(e)
                generation_request.save()
            
            if 'generated_resume' in locals():
                generated_resume.status = 'failed'
                generated_resume.error_message = str(e)
                generated_resume.save()
            
            raise e
    
    def _serialize_profile(self, profile):
        """Serialize user profile data for AI processing"""
        return {
            'full_name': profile.full_name,
            'phone': profile.phone,
            'email': profile.email,
            'linkedin': profile.linkedin,
            'github': profile.github,
            'website': profile.website,
            'location': profile.location,
            'summary': profile.summary,
            'experience': profile.experience,
            'education': profile.education,
            'skills': profile.skills,
            'projects': profile.projects,
            'certifications': profile.certifications,
            'achievements': profile.achievements,
            'languages': profile.languages,
            'interests': profile.interests,
        }
    
    def _create_prompt(self, template, profile, customizations):
        """Create the AI prompt for resume generation"""
        prompt = f"""
You are an expert LaTeX resume generator. Your task is to take a LaTeX template and fill it with user profile data to create a professional resume.

LaTeX Template:
{template.latex_code}

User Profile Data:
{json.dumps(self._serialize_profile(profile), indent=2)}

User Customization Requests:
{customizations or 'No specific customizations requested'}

Instructions:
1. Replace all placeholders in the LaTeX template with actual user data
2. Follow the user's customization requests if any
3. Ensure the generated LaTeX is valid and complete
4. Maintain the original template structure and formatting
5. If the user requests enhancements (like better descriptions, font changes, etc.), implement them appropriately
6. Return ONLY the complete LaTeX code, no explanations or markdown
7.Remove or add sections to the resume based on the users provided data.

Important:
- Replace placeholders like {{full_name}}, {{email}}, etc. with actual values
- Format lists properly (experience, education, skills, projects, etc.)
- Ensure all LaTeX commands are properly formatted
- The output should be a complete, compilable LaTeX document
- Fix the errors in the LaTeX code if any.
- Also just don't add as it is, enhance the resume and make it more professional and attractive.

Generate the complete LaTeX resume now:
"""
        return prompt 