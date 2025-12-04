from django.contrib import admin
from .models import Permission, RolePermission


@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):
    list_display = ('name', 'codename', 'module', 'created_at')
    list_filter = ('module', 'created_at')
    search_fields = ('name', 'codename', 'description')
    ordering = ('module', 'name')


@admin.register(RolePermission)
class RolePermissionAdmin(admin.ModelAdmin):
    list_display = ('role', 'permission', 'granted_at', 'granted_by')
    list_filter = ('role', 'permission', 'granted_at')
    search_fields = ('role__name', 'permission__name')
