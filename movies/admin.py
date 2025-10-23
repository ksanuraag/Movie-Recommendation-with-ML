from django.contrib import admin
from .models import Movie,MyUser,Category,Review


admin.site.register(Movie)
admin.site.register(MyUser)
admin.site.register(Category)
admin.site.register(Review)
