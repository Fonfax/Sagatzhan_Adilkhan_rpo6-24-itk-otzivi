from django.contrib import admin
from .models import CollegeReview, InstagramPost


@admin.register(CollegeReview)
class CollegeReviewAdmin(admin.ModelAdmin):
    list_display = ('college_name', 'source', 'rating', 'sentiment', 'created_at')
    list_filter = ('source', 'sentiment', 'college_name')
    search_fields = ('college_name', 'text')


@admin.register(InstagramPost)
class InstagramPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'likes', 'comments', 'views', 'post_date')
    search_fields = ('title',)