from django.contrib import admin
from .models import Major


@admin.register(Major)
class MajorAdmin(admin.ModelAdmin):
    list_display = ('name', 'holland_types', 'is_active', 'created_at')
    list_filter = ('holland_types', 'is_active', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)
