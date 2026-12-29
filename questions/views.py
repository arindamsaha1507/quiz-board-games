from django.http import HttpRequest
from django.shortcuts import get_object_or_404, redirect, render

from .models import ClueQuestion, Question


def question_detail(request: HttpRequest, pk: int):
    question = get_object_or_404(Question, pk=pk).get_child()
    selected = request.POST.get("answer")
    is_correct = question.is_correct(selected) if selected else None
    next_question = Question.objects.filter(pk__gt=question.pk).order_by("pk").first()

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


def ladder_detail(request: HttpRequest, pk: int):
    question = get_object_or_404(
        ClueQuestion, pk=pk, format=ClueQuestion.Format.LADDERS
    )
    results: dict[str, int] = request.session.get("results", {})
    shown_by_question: dict[str, int] = request.session.get("shown", {})
    key = str(question.pk)
    shown = shown_by_question.get(key, 1)

    if request.method == "POST" and key not in results:
        response = request.POST.get("answer", "").strip()
        if "next_clue" in request.POST:
            shown = min(shown + 1, question.clues.count())
            shown_by_question[key] = shown
            request.session["shown"] = shown_by_question
        elif response:
            correct = question.is_correct(response)
            results[key] = question.points_for(shown) if correct else 0
            request.session["results"] = results

    return render(
        request,
        "questions/ladder.html",
        {
            "question": question,
            "clues": question.visible_clues(shown),
            "has_more": shown < question.clues.count(),
            "points": results.get(key),
        },
    )


def results(request: HttpRequest):
    answers: dict[str, int] = request.session.get("results", {})
    return render(
        request,
        "questions/results.html",
        {
            "score": sum(answers.values()),
            "answered": len(answers),
        },
    )


def restart(request: HttpRequest):
    if request.method == "POST":
        request.session.pop("results", None)
    first = Question.objects.order_by("pk").first()
    if first:
        return redirect("question_detail", pk=first.pk)
    return redirect("results")
