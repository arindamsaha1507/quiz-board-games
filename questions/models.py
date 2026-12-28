from django.core.exceptions import ValidationError
from django.db import models

# Create your models here.


class Question(models.Model):
    """Base class for questions."""

    prompt = models.TextField(blank=True)
    answer = models.CharField(max_length=200)

    def is_correct(self, response: str) -> bool:
        def clean(value):
            return " ".join(value.split()).casefold()

        return clean(response) == clean(self.answer)

    def get_child(self):
        for name in ("multiplechoicequestion", "truefalsequestion"):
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
    """True/False question with a boolean answer."""

    @property
    def options(self) -> list[str]:
        return ["True", "False"]

    def clean(self):
        super().clean()
        if self.answer in ["T", "t", "true"]:
            self.answer = "True"
        elif self.answer in ["F", "f", "false"]:
            self.answer = "False"

        if self.answer not in self.options:
            raise ValidationError(
                {"answer": "The answer must be either 'True' or 'False'."}
            )