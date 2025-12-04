from django.contrib import admin
from .models import Assessment, Answer


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'completed_at', 'dominant_types', 'created_at')
    list_filter = ('completed_at', 'dominant_types')
    search_fields = ('user__email',)
    ordering = ('-created_at',)


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ('assessment', 'question', 'score', 'answered_at')
    list_filter = ('score', 'answered_at')
    search_fields = ('assessment__user__email', 'question__content')
