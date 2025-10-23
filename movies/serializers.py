from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField

from .models import Movie, Category, MyUser,Review



class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields='__all__'

class UserSerializers(serializers.ModelSerializer):
    class Meta:
        model=MyUser
        fields='__all__'

class MovieSerializers(serializers.ModelSerializer):
    category=CategorySerializers(read_only=True,many=True)
    category_id=serializers.PrimaryKeyRelatedField(queryset=Category.objects.all(),source="category",write_only=True,many=True)
    class Meta:
        model=Movie
        fields='__all__'

class ReviewSerializer(serializers.ModelSerializer):
    movie=MovieSerializers(read_only=True)
    movie_id=serializers.PrimaryKeyRelatedField(queryset=Movie.objects.all(),source="movie",write_only=True)
    # user=UserSerializers(read_only=True)
    class Meta:
        model=Review
        fields=['rating','title','comment','user_id','movie_id','movie']


