from django.db import models
from users.models import User


class Permission(models.Model):
    """
    权限表
    """
    name = models.CharField(max_length=100, unique=True)  # 权限名称（如'can_manage_users'）
    codename = models.CharField(max_length=100, unique=True)  # 权限代码名
    description = models.TextField(blank=True, null=True)  # 权限描述
    module = models.CharField(max_length=50)  # 所属模块（如'user_management', 'question_bank'）
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.name)


class RolePermission(models.Model):
    """
    角色权限关联表
    """
    role = models.ForeignKey('users.Role', on_delete=models.CASCADE)  # 引用users应用中的Role模型
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)
    granted_at = models.DateTimeField(auto_now_add=True)
    granted_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='granted_permissions', null=True)

    def __str__(self):
        return f'{self.role.name} - {self.permission.name}'
