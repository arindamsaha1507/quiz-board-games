from typing import TYPE_CHECKING

from django.core.exceptions import ValidationError
from django.db import models

from .answer_check import check_answer

if TYPE_CHECKING:
    from django.db.models.manager import RelatedManager

# Create your models here.


class Question(models.Model):
    """Base class for questions."""

    prompt = models.TextField(blank=True)
    answer = models.CharField(max_length=200)
    accepted_answers = models.TextField(blank=True, help_text="One per line.")
    keywords = models.TextField(blank=True, help_text="One per line.")

    if TYPE_CHECKING:
        clues: RelatedManager[Clue]

    def check_response(self, response: str) -> str:
        presets = [self.answer, *self.accepted_answers.splitlines()]
        return check_answer(response, presets, self.keywords.splitlines())

    def is_correct(self, response: str) -> bool:
        return self.check_response(response) in ("correct", "keyword_match")

    def get_child(self):
        for name in (
            "multiplechoicequestion",
            "truefalsequestion",
            "cluequestion",
            "grillquestion",
            "shortquestion",
            "wordlequestion",
        ):
            if hasattr(self, name):
                return getattr(self, name)
        return self

class Clue(models.Model):
    question = models.ForeignKey(
        Question, on_delete=models.CASCADE, related_name="clues"
    )
    order = models.PositiveIntegerField(default=0)
    text = models.TextField(blank=True)
    image = models.ImageField(upload_to="clues/", blank=True)

    class Meta:
        ordering = ("order",)


class MultipleChoiceQuestion(Question):
    """Multiple choice question with four options and one correct answer."""

    options_text = models.TextField("options", help_text="One option per line.")

    @property
    def options(self) -> list[str]:
        return [line.strip() for line in self.options_text.splitlines() if line.strip()]

    def check_response(self, response: str) -> str:
        return "correct" if response == self.answer else "incorrect"

    def clean(self):
        super().clean()
        if len(self.options) < 2:
            raise ValidationError({"options_text": "Enter at least two options."})
        if len(set(self.options)) != len(self.options):
            raise ValidationError({"options_text": "Options must be different."})
        if self.answer not in self.options:
            raise ValidationError(
                {"answer": "The answer must match one of the options."}
            )

class TrueFalseQuestion(Question):
    """True/False question with a True or False answer."""

    class AnswerChoices(models.TextChoices):
        TRUE = "True", "True"
        FALSE = "False", "False"

    def check_response(self, response: str) -> str:
        return "correct" if response == self.answer else "incorrect"

    @property
    def options(self) -> list[str]:
        return list(self.AnswerChoices.values)

    def clean(self):
        super().clean()
        if self.answer not in self.options:
            raise ValidationError(
                {"answer": "The answer must be either 'True' or 'False'."}
            )


class ClueQuestion(Question):
    """One final answer, with clues revealed one at a time."""

    class Format(models.TextChoices):
        COMMON_THREAD = "thread", "String theory: common thread"
        PREDICTION = "prediction", "String theory: prediction"
        LADDERS = "ladders", "Ladders"

    format = models.CharField(max_length=20, choices=Format.choices)

    def visible_clues(self, shown: int):
        return self.clues.all()[:shown]

    def points_for(self, shown: int) -> int:
        return max(self.clues.count() - shown + 1, 1)


class GrillQuestion(Question):
    """A generic question: a prompt and a typed answer."""

    def clean(self):
        super().clean()
        if not self.prompt.strip():
            raise ValidationError({"prompt": "A Grill needs a prompt."})


class ShortQuestion(Question):
    """A one-line question with a typed answer."""

    def clean(self):
        super().clean()
        prompt = self.prompt.strip()
        if not prompt:
            raise ValidationError({"prompt": "A short question needs a prompt."})
        if len(prompt.splitlines()) > 1:
            raise ValidationError({"prompt": "Keep a short question to one line."})

class WordleQuestion(Question):
    """One-word answer, hinted at by coloured words of the same length."""

    dictionary_words_only = models.BooleanField(default=True)

    def check_response(self, response: str) -> str:
        same = response.strip().casefold() == self.answer.casefold()
        return "correct" if same else "incorrect"

    def clean(self):
        super().clean()
        if not self.answer.isalpha():
            raise ValidationError({"answer": "Use one word, letters only."})
