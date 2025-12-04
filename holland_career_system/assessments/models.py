from django.db import models
from users.models import User
from questions.models import Question


class Assessment(models.Model):
    """
    测评记录表
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    completed_at = models.DateTimeField(null=True, blank=True)
    total_score = models.JSONField(default=dict)  # 存储各维度总分 {"R": 0, "I": 0, "A": 0, "S": 0, "E": 0, "C": 0}
    dominant_types = models.CharField(max_length=10, default='')  # 主要类型（得分最高的1-3种类型）
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'Assessment for {self.user}'


class Answer(models.Model):
    """
    答题记录表
    """
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    score = models.IntegerField()  # 限制在1-5之间
    answered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Answer to question in assessment'

    class Meta:
        constraints = [
            models.CheckConstraint(check=models.Q(score__gte=1) & models.Q(score__lte=5), 
                                 name='score_between_1_and_5')
        ]
