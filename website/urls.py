from django.urls import path

from . import views

app_name = "website"

urlpatterns = [
    path("", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("about/p2", views.about, name="about_p2"),
    path("about/p3", views.about, name="sales"),
    path("about/p1", views.about),
    path("about/p1", views.about),
    path("about/p1/subp1", views.about),
    path("about/p1/subp1/subp1", views.about),
    path("about/s2/p1", views.about),
]