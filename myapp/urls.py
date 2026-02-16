from django.urls import path

from . import views

urlpatterns = [
   
    path("<int:id>", views.book_detail, name="book-detail")
]