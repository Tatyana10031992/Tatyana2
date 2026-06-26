from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('writers/', views.writers_list, name='writers'),
    path('writers/<str:name>/', views.writer_detail, name='writer_detail'),
    path('writers/<str:writer_name>/<str:book_slug>/', views.writer_book_detail, name='writer_book_detail'),
    path('books/', views.books_top, name='books'),
    path('books/<int:position>/', views.book_detail, name='book_detail'),
]

