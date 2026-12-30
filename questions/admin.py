from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms.models import BaseInlineFormSet

from .models import (
    Clue,
    CommonThreadQuestion,
    GrillQuestion,
    LaddersQuestion,
    MissingLinkQuestion,
    MultipleChoiceQuestion,
    MultipleSelectQuestion,
    PredictionQuestion,
    QuestionImage,
    ShortQuestion,
    TrueFalseQuestion,
    WordleQuestion,
)


class ClueInline(admin.TabularInline):
    model = Clue
    extra = 4


class WordleClueFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()
        length = len(self.instance.answer)
        for form in self.forms:
            data = form.cleaned_data
            if data and not data.get("DELETE"):
                word = data.get("text", "")
                if not word.isalpha() or len(word) != length:
                    raise ValidationError(f"Each clue needs {length} letters.")


class WordleClueInline(ClueInline):
    formset = WordleClueFormSet

class ImageInline(admin.TabularInline):
    model = QuestionImage
    extra = 1


class QuestionAdmin(admin.ModelAdmin):
    inlines = (ImageInline,)

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        if not obj.reference_url:
            self.message_user(request, "Please add a reference link.", "warning")


class ClueQuestionAdmin(QuestionAdmin):
    inlines = (ClueInline, ImageInline)
    exclude = ("format",)


class WordleQuestionAdmin(QuestionAdmin):
    inlines = (WordleClueInline, ImageInline)


for model in (
    MultipleChoiceQuestion,
    TrueFalseQuestion,
    GrillQuestion,
    ShortQuestion,
    MultipleSelectQuestion,
    MissingLinkQuestion,
):
    admin.site.register(model, QuestionAdmin)

for model in (LaddersQuestion, CommonThreadQuestion, PredictionQuestion):
    admin.site.register(model, ClueQuestionAdmin)

admin.site.register(WordleQuestion, WordleQuestionAdmin)