from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    title_upper=serializers.SerializerMethodField()
    author_lower=serializers.SerializerMethodField()

    class Meta:
        model=Book
        fields=['id','title','author','title_upper','author_lower']

    def get_title_upper(self,obj):
        return obj.title.upper()

    def get_author_lower(self,obj):
        return obj.author.lower()

