from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.core.paginator import Paginator
from .models import User, Role, UserRole
from .forms import UserProfileForm
from permissions.models import Permission, RolePermission


def is_admin(user):
    """检查用户是否为管理员"""
    return user.is_staff


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    """管理员仪表板"""
    total_users = User.objects.count()
    total_roles = Role.objects.count()
    total_permissions = Permission.objects.count()
    
    context = {
        'total_users': total_users,
        'total_roles': total_roles,
        'total_permissions': total_permissions,
    }
    return render(request, 'admin/dashboard.html', context)


@login_required
@user_passes_test(is_admin)
def user_list(request):
    """用户列表"""
    users = User.objects.all().order_by('-date_joined')
    
    # 分页处理
    paginator = Paginator(users, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
    }
    return render(request, 'admin/users/list.html', context)


@login_required
@user_passes_test(is_admin)
def user_detail(request, user_id):
    """用户详情"""
    user = get_object_or_404(User, id=user_id)
    user_roles = UserRole.objects.filter(user=user).select_related('role')
    
    context = {
        'user_obj': user,
        'user_roles': user_roles,
    }
    return render(request, 'admin/users/detail.html', context)


@login_required
@user_passes_test(is_admin)
def user_edit(request, user_id):
    """编辑用户"""
    user = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, '用户信息更新成功!')
            return redirect('admin_panel:admin_user_detail', user_id=user.id)
    else:
        form = UserProfileForm(instance=user)
    
    context = {
        'form': form,
        'user_obj': user,
    }
    return render(request, 'admin/users/edit.html', context)


@login_required
@user_passes_test(is_admin)
def user_toggle_active(request, user_id):
    """启用/禁用用户"""
    user = get_object_or_404(User, id=user_id)
    
    if request.user != user:  # 不允许用户自己禁用自己
        user.is_active = not user.is_active
        user.save()
        status = "启用" if user.is_active else "禁用"
        messages.success(request, f'用户已{status}!')
    else:
        messages.error(request, '不能禁用自己!')
    
    return redirect('admin_panel:admin_user_list')


@login_required
@user_passes_test(is_admin)
def role_list(request):
    """角色列表"""
    roles = Role.objects.all().order_by('-created_at')
    
    context = {
        'roles': roles,
    }
    return render(request, 'admin/roles/list.html', context)


@login_required
@user_passes_test(is_admin)
def role_create(request):
    """创建角色"""
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        
        if name:
            Role.objects.create(name=name, description=description)
            messages.success(request, '角色创建成功!')
            return redirect('admin_panel:admin_role_list')
        else:
            messages.error(request, '角色名称不能为空!')
    
    return render(request, 'admin/roles/create.html')


@login_required
@user_passes_test(is_admin)
def role_edit(request, role_id):
    """编辑角色"""
    role = get_object_or_404(Role, id=role_id)
    
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        is_active = request.POST.get('is_active') == 'on'
        
        if name:
            role.name = name
            role.description = description
            role.is_active = is_active
            role.save()
            messages.success(request, '角色更新成功!')
            return redirect('admin_panel:admin_role_list')
        else:
            messages.error(request, '角色名称不能为空!')
    
    context = {
        'role': role,
    }
    return render(request, 'admin/roles/edit.html', context)


@login_required
@user_passes_test(is_admin)
def role_delete(request, role_id):
    """删除角色"""
    role = get_object_or_404(Role, id=role_id)
    
    if request.method == 'POST':
        role.delete()
        messages.success(request, '角色删除成功!')
        return redirect('admin_panel:admin_role_list')
    
    context = {
        'role': role,
    }
    return render(request, 'admin/roles/delete.html', context)


@login_required
@user_passes_test(is_admin)
def role_assign_permissions(request, role_id):
    """为角色分配权限"""
    role = get_object_or_404(Role, id=role_id)
    all_permissions = Permission.objects.all()
    
    if request.method == 'POST':
        # 清除现有权限
        RolePermission.objects.filter(role=role).delete()
        
        # 添加新选择的权限
        permission_ids = request.POST.getlist('permissions')
        for perm_id in permission_ids:
            try:
                permission = Permission.objects.get(id=perm_id)
                RolePermission.objects.create(
                    role=role,
                    permission=permission,
                    granted_by=request.user
                )
            except Permission.DoesNotExist:
                continue
        
        messages.success(request, '权限分配成功!')
        return redirect('admin_panel:admin_role_list')
    
    # 获取当前角色的权限
    current_permissions = RolePermission.objects.filter(role=role).values_list('permission_id', flat=True)
    
    context = {
        'role': role,
        'permissions': all_permissions,
        'current_permissions': list(current_permissions),
    }
    return render(request, 'admin/roles/assign_permissions.html', context)