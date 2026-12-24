from django.test import TestCase

from .models import MultipleChoiceQuestion

# Create your tests here.

class QuestionDetailViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Create a sample question for testing
        cls.question = MultipleChoiceQuestion.objects.create(
            text="What is the capital of France?",
            option_a="Berlin",
            option_b="Madrid",
            option_c="Paris",
            option_d="Rome",
            correct_option="c",
        )

    def test_question_detail_view(self):
        # Use the sample question created in setUpTestData
        question = self.question

        # Make a GET request to the question detail view
        response = self.client.get(f"/questions/{question.pk}/")

        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)

        # Check that the question text is in the response
        self.assertContains(response, question.text)

        # Check that the options are in the response
        self.assertContains(response, question.option_a)
        self.assertContains(response, question.option_b)
        self.assertContains(response, question.option_c)
        self.assertContains(response, question.option_d)

    def test_question_detail_view_post(self):
        # Use the sample question created in setUpTestData
        question = self.question

        # Make a POST request to the question detail view with the selected answer
        response = self.client.post(f"/questions/{question.pk}/", {"answer": "c"})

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
        self.client.post(f"/questions/{question.pk}/", {"answer": "c"})

        # Make another POST request with a different answer
        response = self.client.post(f"/questions/{question.pk}/", {"answer": "a"})

        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)

        # Check that the score is not updated in the session
        self.assertEqual(self.client.session["results"][str(question.pk)], True)
        self.assertEqual(response.context["score"], 1)

    def test_multiple_answers_no_change_in_score_incorrect_first(self):
        # Use the sample question created in setUpTestData
        question = self.question

        # Make a POST request to the question detail view with the selected answer
        self.client.post(f"/questions/{question.pk}/", {"answer": "a"})

        # Make another POST request with a different answer
        response = self.client.post(f"/questions/{question.pk}/", {"answer": "c"})

        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)

        # Check that the score is not updated in the session
        self.assertEqual(self.client.session["results"][str(question.pk)], False)
        self.assertEqual(response.context["score"], 0)
