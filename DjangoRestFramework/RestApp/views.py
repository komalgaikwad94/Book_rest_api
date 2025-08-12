from django.shortcuts import render
from rest_framework import viewsets
from .models import Book
from .serializers import BookSerializer
from rest_framework.response import Response


# Create your views here.

class BookViewSets(viewsets.ModelViewSet):
    queryset=Book.objects.all()
    serializer_class=BookSerializer

