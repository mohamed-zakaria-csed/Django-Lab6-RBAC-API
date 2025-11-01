from rest_framework import permissions

class RoleBasedItemPermission(permissions.BasePermission):
    
    
    def has_permission(self, request, view):
        user = request.user
        
        if request.method in permissions.SAFE_METHODS and user.is_authenticated:
            return True
        
        if user.is_admin():
            return True

        if view.action == 'create' and user.is_seller():
            return True
            
        return False

    def has_object_permission(self, request, view, obj):
        user = request.user
        
        if request.method in permissions.SAFE_METHODS:
            return True
        
        if user.is_admin():
            return True

        if user.is_seller():
            return obj.seller == user

        return False