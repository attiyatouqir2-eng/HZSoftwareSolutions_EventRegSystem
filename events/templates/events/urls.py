from django.urls import path
from . import views

urlpatterns = [
    path("all-events-page/", views.all_events_page, name="all-events-page"),
]