import requests
from bs4 import BeautifulSoup

def scrape_quotes(url):
    """Scrape quotes from the given URL"""
    try:
        response = requests.get(url)

        if response.status_code != 200:
            print(f"Error: Failed to fetch page (Status: {response.status_code})")
            return None

        soup = BeautifulSoup(response.text, 'lxml')
        quotes = soup.find_all('div', class_='quote')

        quote_list = []
        for quote in quotes:
            text = quote.find('span', class_='text').text
            author = quote.find('small', class_='author').text
            quote_list.append({'text': text, 'author': author})

        return quote_list

    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return None
    except Exception as e:
        print(f"Error parsing page: {e}")
        return None

def display_quotes(quotes):
    """Display quotes in a nice format"""
    if not quotes:
        print("No quotes to display.")
        return

    print(f"\nFound {len(quotes)} quotes:\n")
    for quote in quotes:
        print(f'"{quote["text"]}"')
        print(f'  - {quote["author"]}\n')

def save_quotes_to_file(quotes, filename="quotes.txt"):
    """Save quotes to a text file"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            for quote in quotes:
                f.write(f'"{quote["text"]}"\n')
                f.write(f'  - {quote["author"]}\n\n')
        print(f"Quotes saved to {filename}")
    except Exception as e:
        print(f"Error saving to file: {e}")

def main():
    url = "http://quotes.toscrape.com"

    print("Scraping quotes from Quotes to Scrape...")
    quotes = scrape_quotes(url)

    if quotes:
        display_quotes(quotes)

        # Ask user if they want to save
        save = input("Do you want to save these quotes to a file? (yes/no): ")
        if save.lower() == 'yes':
            save_quotes_to_file(quotes)

main()

