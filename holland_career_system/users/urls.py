from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
]