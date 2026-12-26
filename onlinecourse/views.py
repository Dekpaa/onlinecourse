from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Choice, Course, Enrollment, Submission

PASS_MARK = 80


def index(request):
    return render(request, "onlinecourse/index.html", {"courses": Course.objects.all()})


def course_details(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    return render(request, "onlinecourse/course_details_bootstrap.html", {"course": course})


def extract_answers(request):
    return [int(value) for key, value in request.POST.items() if key.startswith("choice_")]


@login_required
@require_POST
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    enrollment, _ = Enrollment.objects.get_or_create(user=request.user, course=course)
    submission = Submission.objects.create(enrollment=enrollment)
    submission.choices.set(
        Choice.objects.filter(id__in=extract_answers(request), question__course=course)
    )
    return redirect("onlinecourse:show_exam_result", course.id, submission.id)


@login_required
def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(
        Submission, pk=submission_id,
        enrollment__course=course, enrollment__user=request.user,
    )
    selected_ids = list(submission.choices.values_list("id", flat=True))
    questions = course.question_set.all()
    total = sum(q.grade for q in questions)
    earned = sum(q.grade for q in questions if q.is_get_score(selected_ids))
    grade = round(earned / total * 100) if total else 0
    return render(request, "onlinecourse/exam_result_bootstrap.html", {
        "course": course,
        "questions": questions,
        "selected_ids": selected_ids,
        "grade": grade,
        "passed": grade >= PASS_MARK,
    })
