"""Regression tests for the PostgreSQL edition of DevNotes."""
import secrets

from django.contrib.auth import get_user_model
from django.db import connection
from django.test import TestCase
from django.urls import reverse

from apps.core.choices import VoteTypeChoices
from .models import Category, Post, PostViews, Vote


class BlogTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(title='Тест')
        cls.author = get_user_model().objects.create_user(username='editor', country='Россия')
        cls.post = Post.objects.create(pk=4, category=cls.category, title='Первая',
                                       content='Строка 1\r\nСтрока 2', created_by=cls.author)
        cls.other = Post.objects.create(pk=6, category=cls.category, title='Вторая', content='Ещё')
        for _ in range(2):
            PostViews.objects.create(post=cls.post, ip_addr='127.0.0.1')
        for kind in (VoteTypeChoices.UP, VoteTypeChoices.DOWN, VoteTypeChoices.BOOKMARK):
            Vote.objects.create(post=cls.post, type=kind, created_by=cls.author)

    def test_postgresql_counts_views_and_votes_independently(self):
        self.assertEqual(connection.vendor, 'postgresql')
        first, second = self.client.get('/api/v1/posts/').json()['results']
        self.assertEqual([first['id'], second['id']], [4, 6])
        self.assertEqual((first['view_count'], first['likes_count']), (2, 1))
        self.assertEqual((second['view_count'], second['likes_count']), (0, 0))
        self.assertEqual(first['category']['title'], 'Тест')
        self.assertEqual(first['content'], self.post.content)

    def test_repeated_ip_and_navigation_across_id_gaps(self):
        post = self.client.get('/api/v1/posts/4/').json()['results']
        self.assertEqual((post['prev_id'], post['next_id'], post['view_count']), (None, 6, 2))
        other = self.client.get('/api/v1/posts/6/').json()['results']
        self.assertEqual((other['prev_id'], other['next_id'], other['view_count']), (4, None, 1))

    def test_ipv6_same_address_only_counts_once(self):
        for addr in ('2001:0db8:0:0::1', '2001:db8::1'):
            post = self.client.get('/api/v1/posts/4/', REMOTE_ADDR=addr).json()['results']
            self.assertEqual(post['view_count'], 3)
        self.assertEqual(PostViews.objects.count(), 3)

    def test_invalid_ip_and_unknown_post(self):
        self.assertEqual(self.client.get('/api/v1/posts/4/', REMOTE_ADDR='?').status_code, 200)
        self.assertEqual(self.client.get('/api/v1/posts/5/').status_code, 404)
        self.assertEqual(PostViews.objects.count(), 2)

    def test_foreign_keys(self):
        self.author.delete()
        self.post.refresh_from_db()
        self.assertIsNone(self.post.created_by)
        self.assertTrue(str(Vote.objects.first()))
        self.category.delete()
        self.assertFalse(Post.objects.exists())
        self.assertFalse(PostViews.objects.exists())
        self.assertFalse(Vote.objects.exists())

    def test_admin_login_and_content_pages(self):
        password = secrets.token_urlsafe(27)
        user = get_user_model().objects.create_superuser(username='admin-test', password=password)
        self.assertTrue(self.client.login(username=user.username, password=password))
        for name in ('index', 'posts_post_changelist', 'posts_post_add',
                     'posts_category_changelist', 'authentication_user_changelist'):
            self.assertEqual(self.client.get(reverse('admin:' + name)).status_code, 200)
        response = self.client.get(reverse('admin:posts_post_change', args=[self.post.pk]))
        self.assertContains(response, self.post.title)
