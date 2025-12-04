from django.db import models


class Major(models.Model):
    """
    专业推荐表
    """
    name = models.CharField(max_length=200)
    description = models.TextField()
    holland_types = models.CharField(max_length=20)  # 适配的霍兰德类型（如"RIA", "SEC"等）
    universities = models.TextField(blank=True, null=True)
    career_prospects = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return str(self.name)
