# Movie Recommendation System with Django & Machine Learning

A Django-based **Movie Recommendation System** that allows users to register, login, browse movies, write reviews, mark movies as watched, and receive personalized recommendations using a **content-based machine learning algorithm**.

---

## Features

* User Registration and Login (JWT authentication)
* User Profile Management
* Movie Management (CRUD operations for admin)
* Movie Search (by title, description, or category)
* Add, Update, and Delete Reviews
* Mark Movies as Watched
* Personalized Movie Recommendations using ML
* Tracks watched count for movies
* REST API built with Django REST Framework (DRF)

---

## Technology Stack

* **Backend:** Django, Django REST Framework
* **Authentication:** JWT (djangorestframework-simplejwt)
* **Database:** SQLite / PostgreSQL (configurable)
* **Machine Learning:**

  * TF-IDF Vectorization for movie categories
  * Cosine Similarity for content-based recommendations
  * Weighted by user ratings
* **Frontend:** Can be integrated with React, Vue, or plain HTML/CSS

---

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/movie-recommendation.git
cd movie-recommendation
```

2. **Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Apply migrations**

```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create a superuser (admin)**

```bash
python manage.py createsuperuser
```

6. **Run the development server**

```bash
python manage.py runserver
```

7. **Access the API**

* Admin Panel: `http://127.0.0.1:8000/admin/`
* API Root: `http://127.0.0.1:8000/api/`

---

## API Endpoints

| Endpoint                          | Method | Description                |
| --------------------------------- | ------ | -------------------------- |
| `/api/register/`                  | POST   | Register a new user        |
| `/api/login/`                     | POST   | Login and get JWT tokens   |
| `/api/profile/`                   | GET    | View user profile          |
| `/api/list_movie/`                | GET    | List all movies            |
| `/api/search_item/`               | GET    | Search movies by query     |
| `/api/single_movie/<id>/`         | GET    | View single movie details  |
| `/api/create_movie/`              | POST   | Add new movie (admin only) |
| `/api/update_movie/<id>/`         | PUT    | Update movie (admin only)  |
| `/api/delete_movie/<id>/`         | DELETE | Delete movie (admin only)  |
| `/api/add_review/<movie_id>/`     | POST   | Add review for a movie     |
| `/api/update_review/<review_id>/` | PUT    | Update review              |
| `/api/delete_review/<review_id>/` | DELETE | Delete review              |
| `/api/movie_review/<movie_id>/`   | GET    | List reviews of a movie    |
| `/api/watched_movies/`            | POST   | Mark movie as watched      |
| `/api/recommendations/`           | GET    | Get movie recommendations  |

---

## Machine Learning Approach

The recommendation system uses a **content-based filtering algorithm**:

1. **Feature Extraction:**

   * Movie categories are converted to text and transformed into **TF-IDF vectors**.

2. **Similarity Calculation:**

   * Cosine similarity is computed between movies based on category vectors.

3. **Weighted Recommendation:**

   * User ratings (4 or 5 stars) influence the similarity score.
   * Movies already reviewed or watched are excluded.

4. **Fallback:**

   * If a user has no reviews, the system recommends **popular movies** based on average ratings and review count.

This approach allows personalized recommendations without relying on collaborative data, making it scalable and effective for new users.

---

## Media & Static Files

* Movie images are stored in `/media/moviepic/`
* User profile images are stored in `/media/profile/`

Make sure `MEDIA_URL` and `MEDIA_ROOT` are configured in `settings.py`.

---

## Contributing

1. Fork the repository
2. Create a new branch: `git checkout -b feature-name`
3. Make your changes and commit: `git commit -m "Description"`
4. Push to branch: `git push origin feature-name`
5. Create a pull request

---

## License

MIT License © Anuraag K S

---

## Author

* **Anuraag K S** – (https://github.com/ksanuraag)
