from django.core.management.base import BaseCommand

from onlinecourse.models import Course


class Command(BaseCommand):
    help = "Add a sample course with a mock exam"

    def handle(self, *args, **options):
        course, created = Course.objects.get_or_create(
            name="Introduction to Django",
            defaults={"description": "Learn the basics of building web apps with Django."},
        )
        if not created:
            self.stdout.write("Sample course already exists.")
            return
        lesson = course.lesson_set.create(
            title="Django basics", order=1,
            content="Django uses models for data, views for logic and templates for pages.",
        )
        data = [
            ("Which file usually defines database models?", [("models.py", True), ("urls.py", False), ("admin.py", False)]),
            ("Which are part of Django's MTV pattern?", [("Model", True), ("Template", True), ("Compiler", False)]),
        ]
        for text, choices in data:
            question = course.question_set.create(lesson=lesson, question_text=text, grade=50)
            for choice_text, correct in choices:
                question.choice_set.create(choice_text=choice_text, is_correct=correct)
        self.stdout.write("Sample course created.")
