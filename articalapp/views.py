from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.db.models import Count
from django.http import Http404
from django.shortcuts import redirect, render
from django.utils.text import slugify

from .forms import ArticleCreateForm
from .models import Article, Category


def article_list(request):
    articles = Article.objects.filter(published=True).select_related(
        "author", "category"
    )
    query = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category")

    if query:
        articles = articles.filter(
            Q(title__icontains=query)
            | Q(excerpt__icontains=query)
            | Q(content__icontains=query)
        )
    if category_slug:
        articles = articles.filter(category__slug=category_slug)

    featured_article = None
    if not query and not category_slug and request.GET.get("page", "1") == "1":
        featured_article = articles.first()
        if featured_article:
            articles = articles.exclude(pk=featured_article.pk)

    paginator = Paginator(articles, 9)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(
        request,
        "articalapp/article_list.html",
        {
            "articles": page_obj,
            "featured_article": featured_article,
            "page_obj": page_obj,
            "categories": Category.objects.annotate(article_count=Count("articles")).filter(article_count__gt=0),
            "query": query,
        },
    )


def article_detail(request, slug):
    try:
        article = Article.objects.select_related("author", "category").get(
            slug=slug,
            published=True,
        )
    except Article.DoesNotExist as exc:
        raise Http404("Article does not exist") from exc
    return render(
        request,
        "articalapp/article_detail.html",
        {
            "article": article,
            "related_articles": Article.objects.filter(
                published=True,
                category=article.category,
            ).exclude(pk=article.pk).select_related("author", "category")[:3],
        },
    )


def signup(request):
    if request.user.is_authenticated:
        return redirect("articalapp:article_list")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("articalapp:article_list")
    else:
        form = UserCreationForm()

    return render(request, "articalapp/signup.html", {"form": form})


@login_required
def article_create(request):
    if request.method == "POST":
        form = ArticleCreateForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            base_slug = slugify(article.title) or "article"
            article.slug = base_slug
            suffix = 2
            while Article.objects.filter(slug=article.slug).exists():
                article.slug = f"{base_slug}-{suffix}"
                suffix += 1
            article.published = True
            article.save()
            messages.success(request, "Your article has been published.")
            return redirect(article.get_absolute_url())
    else:
        form = ArticleCreateForm()

    return render(request, "articalapp/article_form.html", {"form": form})
