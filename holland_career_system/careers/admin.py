from django.contrib import admin
from .models import Career


@admin.register(Career)
class CareerAdmin(admin.ModelAdmin):
    list_display = ('name', 'holland_types', 'salary_range', 'is_active', 'created_at')
    list_filter = ('holland_types', 'is_active', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)
