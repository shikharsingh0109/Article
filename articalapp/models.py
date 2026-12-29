from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse
import re


class Category(models.Model):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=80, unique=True)

    class Meta:
        verbose_name_plural = "categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="articles",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="articles",
    )
    excerpt = models.CharField(max_length=300)
    content = models.TextField()
    image = models.ImageField(
        upload_to="article_covers/%Y/%m/",
        blank=True,
    )
    image_url = models.URLField(blank=True)
    published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("articalapp:article_detail", kwargs={"slug": self.slug})

    @property
    def reading_time(self):
        words = re.findall(r"\b[\w'-]+\b", self.content)
        return max(1, round(len(words) / 220))

# Create your models here.
