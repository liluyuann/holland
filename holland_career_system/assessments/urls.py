from django.urls import path
from . import views

urlpatterns = [
    path('', views.assessment_list, name='assessment_list'),
    path('start/', views.start_assessment, name='start_assessment'),
    path('<int:assessment_id>/', views.assessment_detail, name='assessment_detail'),
    path('<int:assessment_id>/question/<int:question_index>/', views.assessment_question, name='assessment_question'),
    path('<int:assessment_id>/result/', views.assessment_result, name='assessment_result'),
]