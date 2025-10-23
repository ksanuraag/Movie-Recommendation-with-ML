from movies import views
from django.urls import path

urlpatterns = [
    path('register/',views.user_register),
    path('login/', views.user_login),
    path('profile/', views.profile_view),
    path('list_movie/', views.list_movie),
    path('search_item/',views.movie_search),
    path('single_movie/<int:id>', views.single_movie),
    path('delete_movie/<int:id>', views.delete_movie),
    path('create_movie/', views.add_movie),
    path('update_movie/<int:id>', views.update_movie),
    path('add_review/<int:movie_id>/', views.add_review),
    path('update_review/<int:review_id>/', views.update_review),
    path('delete_review/<int:review_id>/', views.delete_review),
    path('movie_review/<int:movie_id>/', views.movie_reviews),
    path('watched_movies/<int:movie_id>/',views.mark_movie_as_watched),
    path('recommendations/', views.recommendations_view, name='recommendations'),
]