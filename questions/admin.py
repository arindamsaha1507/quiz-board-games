from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms.models import BaseInlineFormSet

from .models import (
    Clue,
    ClueQuestion,
    GrillQuestion,
    MissingLinkQuestion,
    MultipleChoiceQuestion,
    MultipleSelectQuestion,
    ShortQuestion,
    TrueFalseQuestion,
    WordleQuestion,
)

admin.site.register(MultipleChoiceQuestion)
admin.site.register(TrueFalseQuestion)
admin.site.register(GrillQuestion)
admin.site.register(ShortQuestion)
admin.site.register(MultipleSelectQuestion)
admin.site.register(MissingLinkQuestion)
class ClueInline(admin.TabularInline):
    model = Clue
    extra = 4


@admin.register(ClueQuestion)
class ClueQuestionAdmin(admin.ModelAdmin):
    inlines = (ClueInline,)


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


@admin.register(WordleQuestion)
class WordleQuestionAdmin(admin.ModelAdmin):
    inlines = (WordleClueInline,)
