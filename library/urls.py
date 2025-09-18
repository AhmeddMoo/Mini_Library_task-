from django.urls import path
from .views import BookListView, BookDetailView

urlpatterns = [
    path("all/", BookListView.as_view(), name='all'),
    path("details/<int:pk>/", BookDetailView.as_view(), name='detail'),
]
