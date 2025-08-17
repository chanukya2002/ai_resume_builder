from django.urls import path
from .views import (
    UserRegistrationView, UserLoginView, UserLogoutView,
    UserProfileView, CurrentUserView, check_auth,
    register_page, login_page, logout_page, dashboard, complete_profile
)

app_name = 'users'

urlpatterns = [
    # Frontend URLs
    path('register/', register_page, name='register_page'),
    path('login/', login_page, name='login_page'),
    path('logout/', logout_page, name='logout_page'),
    path('dashboard/', dashboard, name='dashboard'),
    path('complete-profile/', complete_profile, name='complete_profile'),
    
    # API URLs
    path('api/register/', UserRegistrationView.as_view(), name='register'),
    path('api/login/', UserLoginView.as_view(), name='login'),
    path('api/logout/', UserLogoutView.as_view(), name='logout'),
    path('api/profile/', UserProfileView.as_view(), name='profile'),
    path('api/me/', CurrentUserView.as_view(), name='current_user'),
    path('api/check-auth/', check_auth, name='check_auth'),
] 