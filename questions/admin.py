from django.contrib import admin

from .models import (
    Clue,
    ClueQuestion,
    GrillQuestion,
    MultipleChoiceQuestion,
    ShortQuestion,
    TrueFalseQuestion,
)

admin.site.register(MultipleChoiceQuestion)
admin.site.register(TrueFalseQuestion)
admin.site.register(GrillQuestion)
admin.site.register(ShortQuestion)

class ClueInline(admin.TabularInline):
    model = Clue
    extra = 4


@admin.register(ClueQuestion)
class ClueQuestionAdmin(admin.ModelAdmin):
    inlines = (ClueInline,)