from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class MyUser(AbstractUser):
    bio = models.TextField(blank=True, null=True)
    profile_pic=models.ImageField(upload_to='profile/',null=True,default='userpic.jpg')
    date_of_birth=models.DateField(null=True)
    created_at=models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'users'

    def __str__(self):
        return self.username

class Category(models.Model):
    category_name=models.CharField(max_length=200,unique=True)
    class Meta:
        db_table = 'category'

    def __str__(self):
        return self.category_name


class Movie(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    category=models.ManyToManyField(Category)
    movie_pic=models.ImageField(upload_to='moviepic/',default='cinema.jpg',null=True)
    release_date=models.DateField()
    watched_count = models.IntegerField(default=0)
    movie_director=models.CharField(max_length=200)
    rating = models.FloatField(null=True,default=0,max_length=5)
    language=models.CharField(max_length=200,null=True)


    def __str__(self):
        return self.title


# class Watchlist(models.Model):
#     user = models.ForeignKey(MyUser, on_delete=models.CASCADE)
#     movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
#     added_at = models.DateTimeField(auto_now_add=True)

class Review(models.Model):
    user = models.ForeignKey(MyUser, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(default=1,validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    title = models.CharField(max_length=100, blank=True, null=True)
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class WatchedMovie(models.Model):
    user=models.ForeignKey(MyUser,on_delete=models.CASCADE,related_name="users")
    movie=models.ForeignKey(Movie,on_delete=models.CASCADE,related_name="movies")


