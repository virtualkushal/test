from django.shortcuts import get_object_or_404, render
from django.http import Http404
from .models import Book


def book_detail(request, id):

  book = get_object_or_404(Book, pk=id)
  return render(request, "myapp/book_detail.html", {
    "title": book.title,
    "author": book.author,
    "rating": book.rating,
    "is_bestseller": book.is_bestselling
  })