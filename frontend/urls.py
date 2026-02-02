from django.urls import path
from .views import signup_page, login_page, index_page

urlpatterns = [
    path("signup-page/", signup_page),
    path("login-page/", login_page),
    path("", index_page),
    path("index/", index_page),
]