from django.shortcuts import get_object_or_404, render

from .models import MultipleChoiceQuestion


def question_detail(request, pk):
    question = get_object_or_404(MultipleChoiceQuestion, pk=pk)
    selected = request.POST.get("answer")
    next_question = (
        MultipleChoiceQuestion.objects.filter(pk__gt=question.pk).order_by("pk").first()
    )
    return render(
        request,
        "questions/detail.html",
        {
            "question": question,
            "selected": selected,
            "is_correct": selected == question.correct_option,
            "next_question": next_question,
        },
    )