from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView, ProfileView, LogoutView, AdminUserRulesView, AdminUserRuleDetailView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('login/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    
    # Custom Access Control Management for Admins
    path('admin/users/<int:user_id>/rules/', AdminUserRulesView.as_view(), name='admin_user_rules'),
    path('admin/users/<int:user_id>/rules/<int:pk>/', AdminUserRuleDetailView.as_view(), name='admin_user_rule_detail'),
]
