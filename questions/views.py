from django.http import HttpRequest
from django.shortcuts import get_object_or_404, render

from .models import MultipleChoiceQuestion


def question_detail(request: HttpRequest, pk: int):
    question = get_object_or_404(MultipleChoiceQuestion, pk=pk)
    selected = request.POST.get("answer")
    next_question = (
        MultipleChoiceQuestion.objects.filter(pk__gt=question.pk).order_by("pk").first()
    )

    results: dict[str, bool] = request.session.get("results", {})
    key = str(question.pk)

    if selected and key not in results:
        results[key] = selected == question.correct_option
        request.session["results"] = results

    score = sum(results.values())
    return render(
        request,
        "questions/detail.html",
        {
            "question": question,
            "selected": selected,
            "is_correct": selected == question.correct_option,
            "next_question": next_question,
            "score": score,
            "answered": len(results),
        },
    )