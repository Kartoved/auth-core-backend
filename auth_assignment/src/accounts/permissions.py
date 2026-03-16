from rest_framework import permissions
from .models import UserAccessRule

class CustomAccessPermission(permissions.BasePermission):
    """
    Checks if user is authenticated, and then checks if the user has an explicit AccessRule
    for the resource determined by view.required_resource and action determined by view.required_action,
    or falls back to mapping HTTP methods to typical actions.
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if getattr(view, 'exempt_custom_auth', False):
            return True

        if hasattr(view, 'required_resource'):
            resource_name = view.required_resource
        else:
            resource_name = getattr(view, 'basename', view.__class__.__name__)

        if hasattr(view, 'required_action'):
            action_name = view.required_action
        else:
            method_map = {
                'GET': 'read',
                'OPTIONS': 'read',
                'HEAD': 'read',
                'POST': 'write',
                'PUT': 'write',
                'PATCH': 'write',
                'DELETE': 'delete'
            }
            action_name = method_map.get(request.method, 'read')

        has_rule = UserAccessRule.objects.filter(
            user=request.user,
            resource__name=resource_name,
            action__name=action_name
        ).exists()

        return has_rule
