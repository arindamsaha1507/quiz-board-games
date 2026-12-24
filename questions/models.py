from django.db import models

# Create your models here.

class MultipleChoiceQuestion(models.Model):
    """Multiple choice question with four options and one correct answer."""
    
    text = models.TextField()
    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    option_d = models.CharField(max_length=200)
    correct_option = models.CharField(
        max_length=1,
        choices=[("a", "A"), ("b", "B"), ("c", "C"), ("d", "D")],
    )

    def __str__(self):
        return self.text[:60]
