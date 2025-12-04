from django.db import models


class Question(models.Model):
    """
    题目表
    """
    CATEGORY_CHOICES = [
        ('R', '现实型(Realistic)'),
        ('I', '研究型(Investigative)'),
        ('A', '艺术型(Artistic)'),
        ('S', '社会型(Social)'),
        ('E', '企业型(Enterprising)'),
        ('C', '常规型(Conventional)'),
    ]
    
    content = models.TextField()
    category = models.CharField(max_length=1, choices=CATEGORY_CHOICES)
    weight = models.DecimalField(max_digits=3, decimal_places=2, default=1.00)
    order_num = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        # 截取前50个字符作为显示内容
        content_str = str(self.content)
        content_preview = content_str[:50] + '...' if len(content_str) > 50 else content_str
        return f'{self.category}: {content_preview}'

    class Meta:
        ordering = ['order_num']
