from rest_framework.permissions import BasePermission


class IsTaskOwner(BasePermission):
    """
    Allows access only to the owner of the task.
    """

    message = "You do not have permission to access this task."

    def has_object_permission(self, request, view, obj):

        return obj.user == request.user