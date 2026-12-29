from io import BytesIO
import tempfile

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from django.test import override_settings
from PIL import Image

from .models import Article, Category


class ArticleViewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("writer", password="testpass123")
        self.category, _ = Category.objects.get_or_create(
            slug="technology",
            defaults={"name": "Technology"},
        )
        self.article = Article.objects.create(
            title="Django Testing",
            slug="django-testing",
            author=self.user,
            category=self.category,
            excerpt="Learn the basics of Django testing.",
            content="A useful Django testing guide.",
            published=True,
        )

    def test_article_list_contains_published_article(self):
        response = self.client.get(reverse("articalapp:article_list"))
        self.assertContains(response, "Django Testing")
        self.assertContains(response, "Add new article")
        self.assertContains(
            response,
            reverse("articalapp:article_create"),
        )

    def test_article_detail_is_public(self):
        response = self.client.get(
            reverse("articalapp:article_detail", kwargs={"slug": self.article.slug})
        )
        self.assertContains(response, "Django Testing")

    def test_article_search(self):
        response = self.client.get(
            reverse("articalapp:article_list"),
            {"q": "testing"},
        )
        self.assertContains(response, "Django Testing")

    def test_signup_creates_and_logs_in_user(self):
        response = self.client.post(
            reverse("articalapp:signup"),
            {
                "username": "new-reader",
                "password1": "StrongPass!482",
                "password2": "StrongPass!482",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="new-reader").exists())

    def test_article_creation_requires_login(self):
        response = self.client.get(reverse("articalapp:article_create"))
        self.assertRedirects(
            response,
            f"{reverse('articalapp:login')}?next={reverse('articalapp:article_create')}",
        )

    def test_logged_in_user_can_publish_article_with_uploaded_image(self):
        self.client.force_login(self.user)
        image_buffer = BytesIO()
        Image.new("RGB", (2, 2), color="purple").save(image_buffer, format="PNG")
        upload = SimpleUploadedFile(
            "cover.png",
            image_buffer.getvalue(),
            content_type="image/png",
        )

        with tempfile.TemporaryDirectory() as media_root:
            with override_settings(MEDIA_ROOT=media_root):
                response = self.client.post(
                    reverse("articalapp:article_create"),
                    {
                        "title": "A New Story",
                        "category": self.category.pk,
                        "excerpt": "A short story introduction.",
                        "content": "The complete article content.",
                        "image": upload,
                        "image_url": "",
                    },
                )

        self.assertEqual(response.status_code, 302)
        article = Article.objects.get(slug="a-new-story")
        self.assertEqual(article.author, self.user)
        self.assertTrue(article.published)
        self.assertTrue(article.image.name.endswith("cover.png"))

# Create your tests here.
