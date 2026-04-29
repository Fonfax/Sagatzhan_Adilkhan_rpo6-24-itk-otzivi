from django.shortcuts import render
from django.db.models import Count, Avg, Sum
from .models import CollegeReview, InstagramPost


def dashboard(request):
    reviews = CollegeReview.objects.all()
    posts = InstagramPost.objects.all()

    positive_count = reviews.filter(sentiment='positive').count()
    negative_count = reviews.filter(sentiment='negative').count()
    neutral_count = reviews.filter(sentiment='neutral').count()

    college_compare = (
        reviews.values('college_name')
        .annotate(avg_rating=Avg('rating'), total_reviews=Count('id'))
        .order_by('-avg_rating')
    )

    source_compare = (
        reviews.values('source')
        .annotate(total=Count('id'))
    )

    popular_posts = posts.order_by('-likes')[:5]

    total_reviews = reviews.count()
    avg_rating = reviews.aggregate(avg=Avg('rating'))['avg'] or 0
    total_likes = posts.aggregate(total=Sum('likes'))['total'] or 0

    context = {
        'positive_count': positive_count,
        'negative_count': negative_count,
        'neutral_count': neutral_count,
        'college_compare': list(college_compare),
        'source_compare': list(source_compare),
        'popular_posts': popular_posts,
        'total_reviews': total_reviews,
        'avg_rating': round(avg_rating, 2),
        'total_likes': total_likes,
    }

    return render(request, 'analytics/dashboard.html', context)