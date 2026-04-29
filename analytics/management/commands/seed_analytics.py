from django.core.management.base import BaseCommand
from analytics.models import CollegeReview, InstagramPost
from datetime import date, timedelta
import random


class Command(BaseCommand):
    help = "Создает данные для dashboard"

    def handle(self, *args, **kwargs):
        CollegeReview.objects.all().delete()
        InstagramPost.objects.all().delete()

        colleges = [
            "Инновационный технический колледж Алматы",
            "IT Step College",
            "Алматинский колледж связи",
            "Колледж информационных технологий",
        ]

        for i in range(140):
            college = random.choice(colleges)
            source = random.choice(["2GIS", "Instagram"])
            rating = random.choice([2.5, 3, 3.5, 4, 4.2, 4.5, 5])

            if rating >= 4:
                sentiment = "positive"
                text = "Студентам нравится обучение, преподаватели и IT-направления."
            elif rating <= 3:
                sentiment = "negative"
                text = "Есть замечания по расписанию, коммуникации и организации."
            else:
                sentiment = "neutral"
                text = "Колледж нормальный, но есть что улучшить."

            CollegeReview.objects.create(
                college_name=college,
                source=source,
                rating=rating,
                sentiment=sentiment,
                text=text,
                created_at=date.today() - timedelta(days=random.randint(1, 90))
            )

        posts = [
            "День открытых дверей",
            "Проекты студентов по Python",
            "Поступление 2026",
            "Практика студентов в IT",
            "Отзывы выпускников",
            "Студенческая жизнь",
        ]

        for title in posts:
            InstagramPost.objects.create(
                title=title,
                likes=random.randint(100, 1500),
                comments=random.randint(10, 200),
                views=random.randint(800, 20000),
                post_date=date.today() - timedelta(days=random.randint(1, 60))
            )

        self.stdout.write(self.style.SUCCESS("Данные успешно добавлены!"))