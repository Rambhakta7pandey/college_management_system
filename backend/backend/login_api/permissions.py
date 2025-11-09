from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        # If unauthenticated, no
        if not getattr(request, "user", None):
            return False
        return hasattr(request.user, "role") and getattr(request.user, "role", None) == "admin"


class IsProfessor(BasePermission):
    def has_permission(self, request, view):
        if not getattr(request, "user", None):
            return False
        return hasattr(request.user, "role") and getattr(request.user, "role", None) == "professor"


class IsStudent(BasePermission):
    def has_permission(self, request, view):
        if not getattr(request, "user", None):
            return False
        return hasattr(request.user, "role") and getattr(request.user, "role", None) == "student"


class IsOwnerOrAdmin(BasePermission):
    """
    Allow access if the requesting user is the object owner (same id & model),
    or if the requesting user has role 'admin'. For safe methods allow authenticated users.
    """

    def has_object_permission(self, request, view, obj):
        # Admins can do anything
        if hasattr(request.user, "role") and request.user.role == "admin":
            return True

        # For owner check: compare model and id. Because models are separate classes,
        # check same class and same id.
        if request.user is None:
            return False

        # obj might be a model instance (AdminUser/Professor/Student)
        try:
            same_model = obj.__class__ == request.user.__class__
            same_id = getattr(obj, "id", None) == getattr(request.user, "id", None)
            return same_model and same_id
        except Exception:
            return False

    def has_permission(self, request, view):
        # For creation (POST) allow anyone (self registration), for listing restrict to authenticated
        if request.method == "POST":
            return True
        # For safe reads, allow authenticated users (this can be tuned)
        return request.user and request.user.is_authenticated
