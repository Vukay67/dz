from django.contrib import admin
from django.urls import path
from core.views import dice, heads_tails

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dice),
    path('heads/', heads_tails)
]
