from django.contrib import admin
from django.urls import path
from core.templates import *
from users.views import index
from core.views import profile_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", index, name="index"),
    path("profile/", profile_view, name="profile"),
]