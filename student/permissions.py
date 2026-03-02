from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_staff
    
class IsStudent(BasePermission):
    def has_permission(self, request, view):
        return hasattr(request.user, 'student')   