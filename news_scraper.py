import requests
from bs4 import BeautifulSoup
import csv

def scrape_headlines(url):
    """Scrapes news headlines from a given URL."""
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        soup = BeautifulSoup(response.text, 'html.parser')
        
        headlines = []
        # Find all <h2> tags with the 'headline' class
        for item in soup.find_all('h2', class_='headline'):
            if item.a and item.a.text:
                headlines.append(item.a.text.strip())
        
        return headlines
    except requests.exceptions.RequestException as e:
        print(f"Error during web request: {e}")
        return None

def save_to_csv(headlines, filename="headlines.csv"):
    """Saves a list of headlines to a CSV file."""
    if not headlines:
        print("No headlines to save.")
        return
    
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Headline"])
        for headline in headlines:
            writer.writerow([headline])
    print(f"Saved {len(headlines)} headlines to {filename}.")

if __name__ == "__main__":
    url = "http://example.com"  # Replace with a real news site for a functioning example
    print(f"Scraping headlines from {url}...")
    
    scraped_headlines = scrape_headlines(url)
    if scraped_headlines:
        save_to_csv(scraped_headlines)
