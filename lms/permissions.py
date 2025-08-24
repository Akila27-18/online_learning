from django.core.exceptions import PermissionDenied

def require_instructor(user):
    if not user.is_authenticated or not getattr(user, 'role', None) == 'instructor':
        raise PermissionDenied("Instructor role required.")

def require_student(user):
    if not user.is_authenticated or not getattr(user, 'role', None) == 'student':
        raise PermissionDenied("Student role required.")
