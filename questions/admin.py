from django.contrib import admin

from .models import MultipleChoiceQuestion, TrueFalseQuestion

admin.site.register(MultipleChoiceQuestion)
admin.site.register(TrueFalseQuestion)
