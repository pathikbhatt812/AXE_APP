from rest_framework import permissions

class IsUserOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission for UserViewSet to only allow user to edit their own user. Otherwise, GET and POST Only.
    """
    
    def has_permission(self, request, view):
        return True
        
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        if not request.user.is_anonymous:
            return obj == request.user
        
        return False

class IsProfileOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission for ProfileViewSet to only allow user to edit their own profile. Otherwise, GET and POST Only.
    """
    
    def has_permission(self, request, view):
        return True
        
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        if not request.user.is_anonymous:
            return request.user.profile == obj
        
        return False    