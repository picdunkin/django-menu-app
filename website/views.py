from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render


def index(request):
    return render(request, "website/index.html")


def about(request):
    return render(request, "website/about.html")
