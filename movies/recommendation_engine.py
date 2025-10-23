from django.db.models import Avg, Count
from .models import Movie, Review
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def get_recommendations(user_id, top_n=10):
    """
    Content-based movie recommender:
    - Uses TF-IDF on category names
    - Weights by user rating
    - Excludes movies the user already reviewed
    """
    user_reviews = Review.objects.filter(user_id=user_id)

    # Fallback if user has no reviews
    if not user_reviews.exists():
        return get_popular_movies(top_n)

    all_movies = Movie.objects.prefetch_related('category').all()
    if not all_movies.exists():
        return []

    movie_ids = []
    category_texts = []
    for movie in all_movies:
        movie_ids.append(movie.id)
        category_texts.append(" ".join([c.category_name for c in movie.category.all()]))

    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(category_texts)

    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

    liked_reviews = [r for r in user_reviews if r.rating >= 4]
    if not liked_reviews:
        return get_popular_movies(top_n)

    movie_scores = {}
    similarity_threshold = 0.1

    for review in liked_reviews:
        liked_movie_id = review.movie_id
        liked_rating = review.rating

        if liked_movie_id in movie_ids:
            idx = movie_ids.index(liked_movie_id)
            sim_scores = list(enumerate(cosine_sim[idx]))

            for i, score in sim_scores:
                if score <= similarity_threshold:
                    continue

                movie_id = movie_ids[i]
                if movie_id == liked_movie_id or movie_id in [r.movie_id for r in user_reviews]:
                    continue

                movie_scores[movie_id] = movie_scores.get(movie_id, 0) + (score * liked_rating)

    recommended = sorted(movie_scores.items(), key=lambda x: x[1], reverse=True)[:top_n]

    if recommended:
        return [mid for mid, _ in recommended]
    else:
        return get_popular_movies(top_n)


def get_popular_movies(top_n=10):
    popular = (
        Movie.objects.annotate(
            avg_rating=Avg('review__rating'),
            review_count=Count('review')
        )
        .filter(review_count__gte=1)
        .order_by('-avg_rating', '-review_count')[:top_n]
    )
    return [m.id for m in popular]
