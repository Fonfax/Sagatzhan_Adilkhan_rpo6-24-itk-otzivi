from django.db import models


class CollegeReview(models.Model):
    SOURCE_CHOICES = [
        ('2GIS', '2GIS'),
        ('Instagram', 'Instagram'),
    ]

    SENTIMENT_CHOICES = [
        ('positive', 'Положительный'),
        ('negative', 'Отрицательный'),
        ('neutral', 'Нейтральный'),
    ]

    college_name = models.CharField(max_length=200)
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES)
    rating = models.FloatField(default=0)
    sentiment = models.CharField(max_length=20, choices=SENTIMENT_CHOICES)
    text = models.TextField()
    created_at = models.DateField()

    def __str__(self):
        return f"{self.college_name} - {self.source} - {self.rating}"


class InstagramPost(models.Model):
    title = models.CharField(max_length=200)
    likes = models.IntegerField(default=0)
    comments = models.IntegerField(default=0)
    views = models.IntegerField(default=0)
    post_date = models.DateField()

    def __str__(self):
        return self.title