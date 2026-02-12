from rest_framework import generics
from .models import Book
from .serializers import BookSerializer

# This view handles LISTING all books and CREATING new ones
class BookListCreate(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

# This view handles RETRIEVING, UPDATING, and DELETING a single book
class BookDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer