from django.http import HttpRequest
from django.shortcuts import get_object_or_404, redirect, render

from .models import MultipleChoiceQuestion


def question_detail(request: HttpRequest, pk: int):
    question = get_object_or_404(MultipleChoiceQuestion, pk=pk)
    selected = request.POST.get("answer")
    is_correct = question.is_correct(selected) if selected else None
    next_question = (
        MultipleChoiceQuestion.objects.filter(pk__gt=question.pk).order_by("pk").first()
    )

    results: dict[str, bool] = request.session.get("results", {})
    key = str(question.pk)

    if selected and key not in results and is_correct is not None:
        results[key] = is_correct
        request.session["results"] = results

    score = sum(results.values())
    return render(
        request,
        "questions/detail.html",
        {
            "question": question,
            "selected": selected,
            "is_correct": is_correct,
            "next_question": next_question,
            "score": score,
            "answered": len(results),
        },
    )


def results(request):
    answers = request.session.get("results", {})
    return render(
        request,
        "questions/results.html",
        {
            "score": sum(answers.values()),
            "answered": len(answers),
        },
    )


def restart(request):
    if request.method == "POST":
        request.session.pop("results", None)
    first = MultipleChoiceQuestion.objects.order_by("pk").first()
    if first:
        return redirect("question_detail", pk=first.pk)
    return redirect("results")
