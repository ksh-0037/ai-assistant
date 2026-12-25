import requests

SPAM_URL = "https://spam-classifier-klmy.onrender.com/predict"
MOVIE_URL = "https://movie-recommender-2-rbrj.onrender.com/api/recommend"


def check_spam(text):
    """Check whether a message is spam or ham."""
    response = requests.post(SPAM_URL, json={"text": text}, timeout=90)
    response.raise_for_status()
    return response.json()


def recommend_movies(movie):
    """Suggest movies similar to the given movie."""
    response = requests.get(MOVIE_URL, params={"movie": movie}, timeout=90)
    return response.json()


if __name__ == "__main__":
    print(check_spam("You won a free prize! Call now."))
    print(recommend_movies("up"))