from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsStaffOrReadOnly(BasePermission):
    """Чтение — всем, добавление/изменение/удаление — только staff."""

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)


class IsOwnerOrStaffReadOnly(BasePermission):
    """Заказы: читать свои (или все для staff), менять — только staff."""

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated
        return bool(request.user and request.user.is_staff)

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return request.user.is_staff or obj.user == request.user
        return request.user.is_staff


class IsSelfOrStaff(BasePermission):
    """Пользователи: видеть/менять себя, staff — всех."""

    def has_permission(self, request, view):
        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return request.user.is_staff or obj == request.user
        if request.method in ('PUT', 'PATCH'):
            return request.user.is_staff or obj == request.user
        return request.user.is_staff

