from django.db import transaction
from django.db.models import Count, Q, Subquery
from rest_framework.exceptions import NotFound

from apps.core.choices import VoteTypeChoices
from apps.core.utils import get_ip
from apps.posts.models import Post, PostViews


class PostService:
    @staticmethod
    def get_posts():
        # Joining two child tables must not multiply their counts.
        return Post.objects.select_related('category').annotate(
            view_count=Count('post_views', distinct=True),
            likes_count=Count('votes', filter=Q(votes__type=VoteTypeChoices.UP), distinct=True),
        ).order_by('id')

    @staticmethod
    @transaction.atomic
    def get_post(request, post_id):
        # Lock only the parent, not an aggregate or a nullable joined row.
        # Legacy data may contain multiple views from the same IP address.
        try:
            Post.objects.select_for_update().only('id').get(pk=post_id)
        except Post.DoesNotExist as exc:
            raise NotFound('Статья не найдена.') from exc

        ip = get_ip(request)
        if ip and not PostViews.objects.filter(post_id=post_id, ip_addr=ip).exists():
            PostViews.objects.create(post_id=post_id, ip_addr=ip)

        return Post.objects.select_related('category').annotate(
            view_count=Count('post_views'),
            prev_id=Subquery(Post.objects.filter(pk__lt=post_id).order_by('-pk').values('pk')[:1]),
            next_id=Subquery(Post.objects.filter(pk__gt=post_id).order_by('pk').values('pk')[:1]),
        ).get(pk=post_id)
