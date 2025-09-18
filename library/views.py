from django.shortcuts import render,redirect
from .models import Book
from django.views.generic import ListView,DetailView

class BookListView(ListView):
    model=Book
    template_name='books/list_view.html'
    context_object_name='books'

class BookDetailView(DetailView):
    model=Book
    template_name='books/list_detial.html'
    context_object_name='detail'    


# Create your views here.
