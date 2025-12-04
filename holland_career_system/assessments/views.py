from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Assessment, Answer
from questions.models import Question
from collections import defaultdict
import json


@login_required
def assessment_list(request):
    """
    显示用户的测评历史记录
    """
    assessments = Assessment.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'assessments/list.html', {'assessments': assessments})


@login_required
def start_assessment(request):
    """
    开始新的测评
    """
    # 创建新的测评实例
    assessment = Assessment.objects.create(user=request.user)
    return redirect('assessment_question', assessment_id=assessment.id, question_index=1)


@login_required
def assessment_detail(request, assessment_id):
    """
    显示测评详情
    """
    assessment = get_object_or_404(Assessment, id=assessment_id, user=request.user)
    return render(request, 'assessments/detail.html', {'assessment': assessment})


@login_required
def assessment_question(request, assessment_id, question_index):
    """
    显示测评问题
    """
    assessment = get_object_or_404(Assessment, id=assessment_id, user=request.user)
    
    # 获取所有问题总数
    total_questions = Question.objects.filter(is_active=True).count()
    
    # 如果索引超出范围，转到结果页面
    if question_index > total_questions:
        return redirect('assessment_result', assessment_id=assessment.id)
    
    # 获取当前问题
    try:
        question = Question.objects.filter(is_active=True)[question_index-1]
    except IndexError:
        messages.error(request, '问题不存在')
        return redirect('assessment_list')
    
    # 处理答案提交
    if request.method == 'POST':
        score = request.POST.get('score')
        if score and score.isdigit() and 1 <= int(score) <= 5:
            # 保存答案
            Answer.objects.create(
                assessment=assessment,
                question=question,
                score=int(score)
            )
            
            # 如果还有下一个问题，跳转到下一个问题
            if question_index < total_questions:
                return redirect('assessment_question', assessment_id=assessment.id, question_index=question_index+1)
            else:
                # 没有更多问题，计算结果并跳转到结果页面
                calculate_assessment_result(assessment)
                return redirect('assessment_result', assessment_id=assessment.id)
        else:
            messages.error(request, '请选择一个有效的评分')
    
    return render(request, 'assessments/question.html', {
        'assessment': assessment,
        'question': question,
        'question_index': question_index,
        'total_questions': total_questions
    })


@login_required
def assessment_result(request, assessment_id):
    """
    显示测评结果
    """
    assessment = get_object_or_404(Assessment, id=assessment_id, user=request.user)
    
    # 如果测评尚未完成，重新计算结果
    if not assessment.completed_at:
        calculate_assessment_result(assessment)
    
    # 解析结果数据
    scores = assessment.total_score if isinstance(assessment.total_score, dict) else json.loads(assessment.total_score)
    
    return render(request, 'assessments/result.html', {
        'assessment': assessment,
        'scores': scores
    })


def calculate_assessment_result(assessment):
    """
    计算测评结果
    """
    from django.utils import timezone
    
    # 初始化各类型得分
    scores = defaultdict(int)
    
    # 获取所有答案
    answers = Answer.objects.filter(assessment=assessment).select_related('question')
    
    # 计算各类型得分
    for answer in answers:
        category = answer.question.category
        scores[category] += answer.score * float(answer.question.weight)
    
    # 确定主导类型
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    dominant_types = ''.join([item[0] for item in sorted_scores[:3]])
    
    # 更新测评记录
    assessment.total_score = dict(scores)
    assessment.dominant_types = dominant_types
    assessment.completed_at = timezone.now()
    assessment.save()
    
    return scores
