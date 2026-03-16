from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import UserRegisterSerializer, UserProfileSerializer, UserAccessRuleSerializer
from .models import UserAccessRule, Resource, Action

User = get_user_model()

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = (permissions.AllowAny,)

class ProfileView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_object(self):
        return self.request.user

    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save()

class LogoutView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)

class IsAdminPermission(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin

class AdminUserRulesView(generics.ListCreateAPIView):
    serializer_class = UserAccessRuleSerializer
    permission_classes = (IsAdminPermission,)

    def get_queryset(self):
        user_id = self.kwargs['user_id']
        return UserAccessRule.objects.filter(user_id=user_id)

    def perform_create(self, serializer):
        user = generics.get_object_or_404(User, pk=self.kwargs['user_id'])
        serializer.save(user=user)

class AdminUserRuleDetailView(generics.RetrieveDestroyAPIView):
    serializer_class = UserAccessRuleSerializer
    permission_classes = (IsAdminPermission,)
    
    def get_queryset(self):
        user_id = self.kwargs['user_id']
        return UserAccessRule.objects.filter(user_id=user_id)
