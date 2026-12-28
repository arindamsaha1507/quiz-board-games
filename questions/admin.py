from django.contrib import admin

from .models import Clue, ClueQuestion, MultipleChoiceQuestion, TrueFalseQuestion

admin.site.register(MultipleChoiceQuestion)
admin.site.register(TrueFalseQuestion)


class ClueInline(admin.TabularInline):
    model = Clue
    extra = 4


@admin.register(ClueQuestion)
class ClueQuestionAdmin(admin.ModelAdmin):
    inlines = (ClueInline,)