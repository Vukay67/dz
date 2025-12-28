from django.contrib import admin
from django.urls import path
from core.views import dice

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dice)
]
