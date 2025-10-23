from django.urls import path
from .views import index_view, cat_stats_view

urlpatterns = [
    path('', index_view, name='index'),
    path('cat_stats/', cat_stats_view, name='cat_stats'),
]


