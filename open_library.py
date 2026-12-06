import requests

SEARCH_URL = "https://openlibrary.org/search.json"


class SearchError(Exception):
    """Raised when Open Library can't give back results for a search."""


def search_books(query):
    params = {
        "q": query,
        "limit": 10,
        "fields": "key,title,author_name,ratings_average",
    }
    try:
        response = requests.get(SEARCH_URL, params=params, timeout=10)
    except requests.RequestException:
        raise SearchError("Could not reach Open Library. Check your internet connection.")

    # Open Library rejects searches that are too broad (like "a" or "the")
    if response.status_code != 200:
        raise SearchError("Too many results. Please be more specific.")

    data = response.json()

    results = []
    for book in data["docs"]:
        authors = book.get("author_name")
        results.append({
            "id": book.get("key"),
            "title": book.get("title", "Unknown"),
            "author": authors[0] if authors else "Unknown",
            # None (not "N/A") so data_storage accepts books with no online rating
            "online_rating": book.get("ratings_average"),
        })
    return results
