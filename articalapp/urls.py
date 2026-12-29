from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

app_name = "articalapp"

urlpatterns = [
    path("", views.article_list, name="article_list"),
    path("article/new/", views.article_create, name="article_create"),
    path("article/<slug:slug>/", views.article_detail, name="article_detail"),
    path("signup/", views.signup, name="signup"),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="articalapp/login.html"),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
