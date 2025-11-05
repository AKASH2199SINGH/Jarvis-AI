import requests
from bs4 import BeautifulSoup
import wikipedia

# Wikipedia search
def search_wikipedia(query):
    try:
        query = query.replace("wikipedia", "").strip()
        result = wikipedia.summary(query, sentences=3)
        return result
    except:
        return "Sorry, I couldn't fetch information from Wikipedia."

# Simple Google search scraping
def search_google(query):
    try:
        query = query.replace("search", "").strip()
        url = f"https://www.google.com/search?q={query}"
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Extract snippets
        results = []
        for g in soup.find_all("div", class_="BNeawe s3v9rd AP7Wnd"):
            text = g.get_text()
            if text not in results and len(results) < 5:
                results.append(text)
        
        return "\n".join(results) if results else "No results found."
    except Exception as e:
        return f"Error fetching Google search: {e}"
