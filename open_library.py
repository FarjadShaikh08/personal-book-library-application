import requests

SEARCH_URL = "https://openlibrary.org/search.json"


def search_books(query):
    params = {
        "q": query,
        "limit": 10,
        "fields": "key,title,author_name,ratings_average",
    }
    response = requests.get(SEARCH_URL, params=params, timeout=10)
    data = response.json()

    results = []
    for book in data["docs"]:
        authors = book.get("author_name")
        results.append({
            "id": book.get("key"),
            "title": book.get("title", "Unknown"),
            "author": authors[0] if authors else "Unknown",
            "online_rating": book.get("ratings_average", "N/A"),
        })
    return results