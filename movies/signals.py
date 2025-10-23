from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import WatchedMovie, Movie

@receiver(post_save, sender=WatchedMovie)
def increase_movie_views_count(sender, instance, created, **kwargs):
    if created:  # Only when a new watched record is created
        movie = instance.movie
        movie.watched_count += 1
        movie.save()