from django.urls import path
from . import views_admin

app_name = 'admin_panel'

urlpatterns = [
    # 管理员仪表板
    path('', views_admin.admin_dashboard, name='admin_dashboard'),
    
    # 用户管理
    path('users/', views_admin.user_list, name='admin_user_list'),
    path('users/<int:user_id>/', views_admin.user_detail, name='admin_user_detail'),
    path('users/<int:user_id>/edit/', views_admin.user_edit, name='admin_user_edit'),
    path('users/<int:user_id>/toggle-active/', views_admin.user_toggle_active, name='admin_user_toggle_active'),
    
    # 角色管理
    path('roles/', views_admin.role_list, name='admin_role_list'),
    path('roles/create/', views_admin.role_create, name='admin_role_create'),
    path('roles/<int:role_id>/edit/', views_admin.role_edit, name='admin_role_edit'),
    path('roles/<int:role_id>/delete/', views_admin.role_delete, name='admin_role_delete'),
    path('roles/<int:role_id>/assign-permissions/', views_admin.role_assign_permissions, name='admin_role_assign_permissions'),
]