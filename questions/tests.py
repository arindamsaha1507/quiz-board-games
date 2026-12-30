from django.core.exceptions import ValidationError
from django.test import SimpleTestCase, TestCase

from .answer_check import check_answer
from .models import MultipleChoiceQuestion, MultipleSelectQuestion, ShortQuestion
from .wordle import letter_colours

# Create your tests here.

class QuestionDetailViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Create a sample question for testing
        cls.question = MultipleChoiceQuestion.objects.create(
            prompt="What is the capital of France?",
            options_text="Berlin\nMadrid\nParis\nRome",
            answer="Paris",
        )

    def test_question_detail_view(self):
        # Use the sample question created in setUpTestData
        question = self.question

        # Make a GET request to the question detail view
        response = self.client.get(f"/questions/{question.pk}/")

        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)

        # Check that the question text is in the response
        self.assertContains(response, question.prompt)

        # Check that the options are in the response
        for option in question.options:
            self.assertContains(response, option)

    def test_question_detail_view_post(self):
        # Use the sample question created in setUpTestData
        question = self.question

        # Make a POST request to the question detail view with the selected answer
        response = self.client.post(f"/questions/{question.pk}/", {"answer": "Paris"})

        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)

        # Check that the selected answer is in the response
        self.assertContains(response, "Correct!")

        # Check that the score is updated in the session
        self.assertEqual(self.client.session["results"][str(question.pk)], True)
        self.assertEqual(response.context["score"], 1)

    def test_multiple_answers_no_change_in_score_correct_first(self):
        # Use the sample question created in setUpTestData
        question = self.question

        # Make a POST request to the question detail view with the selected answer
        self.client.post(f"/questions/{question.pk}/", {"answer": "Paris"})

        # Make another POST request with a different answer
        response = self.client.post(f"/questions/{question.pk}/", {"answer": "Berlin"})

        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)

        # Check that the score is not updated in the session
        self.assertEqual(self.client.session["results"][str(question.pk)], True)
        self.assertEqual(response.context["score"], 1)

    def test_multiple_answers_no_change_in_score_incorrect_first(self):
        # Use the sample question created in setUpTestData
        question = self.question

        # Make a POST request to the question detail view with the selected answer
        self.client.post(f"/questions/{question.pk}/", {"answer": "Berlin"})

        # Make another POST request with a different answer
        response = self.client.post(f"/questions/{question.pk}/", {"answer": "Paris"})

        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)

        # Check that the score is not updated in the session
        self.assertEqual(self.client.session["results"][str(question.pk)], False)
        self.assertEqual(response.context["score"], 0)


class CheckAnswerTests(SimpleTestCase):
    def test_keywords_in_a_sentence(self):
        result = check_answer(
            "They are all named after Rivers!", [], ["named", "rivers"]
        )
        self.assertEqual(result, "keyword_match")

    def test_no_keywords_does_not_accept_everything(self):
        self.assertEqual(check_answer("anything", ["Rivers"], []), "review")


class ShortQuestionTests(TestCase):
    def test_multiline_prompt_is_rejected(self):
        question = ShortQuestion(prompt="One\nTwo", answer="x")
        with self.assertRaises(ValidationError):
            question.full_clean()


class LetterColourTests(SimpleTestCase):
    def test_repeated_letter_is_coloured_only_once(self):
        self.assertEqual(
            letter_colours("LLAMA", "HELLO"),
            ["yellow", "yellow", "grey", "grey", "grey"],
        )

    def test_green_takes_priority_over_yellow(self):
        self.assertEqual(
            letter_colours("EERIE", "THEME"),
            ["yellow", "grey", "grey", "grey", "green"],
        )


class MultipleSelectTests(SimpleTestCase):
    def test_order_matters_only_when_ordered(self):
        question = MultipleSelectQuestion(answer="Sahara\nThar")
        self.assertTrue(question.is_correct("Thar\nSahara"))

        question.ordered = True
        self.assertFalse(question.is_correct("Thar\nSahara"))