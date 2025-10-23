from django.shortcuts import render
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from django.contrib.auth import authenticate
from .serializers import MovieSerializers,CategorySerializers,UserSerializers,ReviewSerializer
from .models import Category,Movie,MyUser,Review,WatchedMovie
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.db.models import Q
from .recommendation_engine import get_recommendations

@api_view(['POST'])
@permission_classes([AllowAny])
def user_register(request):
    name=request.data.get('username')
    password=request.data.get('password')
    first_name=request.data.get('first_name')
    last_name=request.data.get('last_name')
    email=request.data.get('email')
    bio=request.data.get('bio')
    date_of_birth=request.data.get('date_of_birth')
    profile_pic=request.FILES.get('profile_pic')
    if not name or not password:
        return Response('Username and password are required')

    if MyUser.objects.filter(username=name).exists():
        return Response('Username already exists')

    user = MyUser.objects.create_user(username=name, password=password,first_name=first_name,last_name=last_name,email=email,bio=bio,date_of_birth=date_of_birth,profile_pic=profile_pic)
    return Response('User created successfully')


@api_view(['POST'])
@permission_classes([AllowAny])
def user_login(request):
    name=request.data.get('username')
    password=request.data.get('password')
    user=authenticate(username=name,password=password)
    if user is None:#object match or none
        return Response({'errors':"invalid password or username"})
    refresh=RefreshToken.for_user(user)
    print(type(refresh))
    print(type(refresh.access_token))
    return Response({'refresh':str(refresh),'access':str(refresh.access_token)})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile_view(request):
    user_obj=request.user
    serializer=UserSerializers(user_obj,many=False)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def list_movie(request):
    movie=Movie.objects.all()
    movie_serializer=MovieSerializers(movie,many=True)
    x=movie_serializer.data
    return Response(x)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def single_movie(request,id):
    try:
        single_movie=Movie.objects.get(id=id)
        single_serializer=MovieSerializers(single_movie,many=False,user=request.user)
        x=single_serializer.data
        return Response(x)
    except Movie.DoesNotExist:
        return Response()

@api_view(['POST'])
@permission_classes([IsAdminUser])
def add_movie(request):
    add_movie=MovieSerializers(data=request.data)
    if add_movie.is_valid():
        add_movie.save()
        return Response('Movie Created Succesfully')
    else:
        return Response(add_movie.errors)

@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def delete_movie(request,id):
    try:
        movie_post=Movie.objects.get(id=id)
        movie_post.delete()
        return Response('Deleted')
    except Movie.DoesNotExist:
        return Response('Movie not found')


@api_view(['PUT'])
@permission_classes([IsAdminUser])
def update_movie(request,id):
    try:
        movie_upd=Movie.objects.get(id=id)
        movie_serializer=MovieSerializers(data=request.data,instance=movie_upd,partial=True)
        if movie_serializer.is_valid():
            movie_serializer.save()
            return Response('movie updated')
        else:
            return Response(movie_serializer.errors)
    except Movie.DoesNotExist:
        return Response('Movie not found')


@api_view(['GET'])
@permission_classes([AllowAny])
def movie_search(request):
    query = request.query_params.get('q')
    if not query:
        return Response('Please provide a search query')

    movies = Movie.objects.filter(
        Q(title__icontains=query) |
        Q(description__icontains=query) |
        Q(categories__name__icontains=query)
    )

    serializer = MovieSerializers(movies, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_review(request, movie_id):
    try:
        movie = Movie.objects.get(id=movie_id)
        if Review.objects.filter(user=request.user, movie=movie).exists():
            return Response("already reviewed this movie")

        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user, movie=movie)
            return Response("review added successfully")
        return Response(serializer.errors)
    except Movie.DoesNotExist:
        return Response("movie not found")

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_review(request, review_id):
    try:
        review = Review.objects.get(id=review_id, user=request.user)
        serializer = ReviewSerializer(review, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response("updated")
        return Response(serializer.errors)
    except Review.DoesNotExist:
        return Response("review not found")


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_review(request, review_id):
    try:
        review = Review.objects.get(id=review_id, user=request.user)
        review.delete()
        return Response("deleted")
    except Review.DoesNotExist:
        return Response("review not found")

@api_view(['GET'])
@permission_classes([AllowAny])
def movie_reviews(request, movie_id):
    try:
        movie = Movie.objects.get(id=movie_id)
        reviews = movie.review_set.all()
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)
    except Movie.DoesNotExist:
        return Response("movie not found")

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def mark_movie_as_watched(request):
    try:
        movie_id = request.data.get('movie_id')
        if not movie_id:
            return Response({"error": "movie_id is required"}, status=400)

        movie = Movie.objects.get(id=movie_id)

        # Check if already watched by the user
        if WatchedMovie.objects.filter(user=request.user, movie=movie).exists():
            return Response({"message": "Already marked as watched"})

        # Creating this will trigger the signal
        WatchedMovie.objects.create(user=request.user, movie=movie)
        # movie_watch_obj = WatchedMovie()
        # movie_watch_obj.user = request.user
        # movie_watch_obj.movie = movie
        # movie_watch_obj.save()

        return Response({"message": "Movie marked as watched"})

    except Movie.DoesNotExist:
        return Response({"error": "Movie not found"}, status=404)
    except Exception as error:
        return Response({"error": str(error)}, status=500)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def recommendations_view(request):
    rec_ids = get_recommendations(request.user.id)
    movies = Movie.objects.filter(id__in=rec_ids)
    serializer = MovieSerializers(movies, many=True)
    return Response(serializer.data)