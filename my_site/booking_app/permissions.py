from rest_framework.permissions import BasePermission

class CheckBooking(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.role == 'client':
            return True
        elif request.user.status == 'client'and obj.room.room_status == 'свободный':
            return True
        return False

class CheckReview(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'client'

class CheckOwner(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'owner'
