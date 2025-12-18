import requests
from bs4 import BeautifulSoup

def scrape_all_pages(base_url, max_pages=None):
    all_quotes = []
    page_num = 1

    while True:
        if max_pages and page_num > max_pages:
            print(f"Reached maximum of {max_pages} pages.")
            break

        url = f"{base_url}/page/{page_num}/"
        print(f"Scraping page {page_num}")

        try:
            response = requests.get(url)
            if response.status_code != 200:
                print(f"Error: Status {response.status_code}")
                break

            soup = BeautifulSoup(response.text, "lxml")
            quotes = soup.find_all("div", class_="quote")

            if len(quotes) == 0:
                print(f"No more quotes found. Stopped at page {page_num}.")
                break

            for quote in quotes:
                text = quote.find("span", class_="text").text
                author = quote.find("small", class_="author").text
                all_quotes.append({"text": text, "author": author})
            
            print(f"  found {len(quotes)} quotes")
            page_num += 1
        
        except Exception as e:
            print(f"Error on page {page_num}: {e}")
            break
    return all_quotes

def display_quotes(quotes):
    """Display quotes in a nice format"""
    if not quotes:
        print("No quotes were found!")
        return
    
    print(f"\n{'='*60}")
    print(f"Total quotes scraped: {len(quotes)}")
    print(f"{'='*60}\n")

    for i, quote in enumerate(quotes, 1):
        print(f'{i}. "{quote["text"]}"')
        print(f'  - {quote["author"]}\n')

def save_quotes_to_file(quotes, filename="all_quotes.txt"):
    """Save quotes to a text file"""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Total Quotes: {len(quotes)}\n")
            f.write(f"{'='*60}\n\n")

            for i, quote in enumerate(quotes, 1):
                f.write(f'{i}. "{quote["text"]}"\n')
                f.write(f'   - {quote["author"]}\n\n')
        
        print(f"✓ Quotes saved to {filename}")
    except Exception as e:
        print(f"Error saving to file: {e}")

def main():
    base_url = "http://quotes.toscrape.com"

    "Ask the user for how many pages to scrape"
    print("*** Multiple page scraper application ***")
    print('='*60)
    choice = input("Scrape all pages or limit? (all/limit): ").lower()

    max_pages = None
    if choice == "limit":
        try:
            max_pages = int(input("How many pages would you like to scrape? "))
        except ValueError:
            print("Invalid number, scraping all pages instead.")
    
    print("\nStarting scrape...")
    quotes = scrape_all_pages(base_url, max_pages)

    print(f"\n{'='*60}")
    print(f"✓ Total quotes scraped: {len(quotes)}")
    print(f"{'='*60}\n")
    
    # Ask what to do with the data
    action = input("What would you like to do?\n1. Display all quotes\n2. Save to file\n3. Both\nChoice (1/2/3): ")

    if action == '1':
        display_quotes(quotes)
    elif action == '2':
        save_quotes_to_file(quotes)
    elif action == '3':
        display_quotes(quotes)
        save_quotes_to_file(quotes)
    else:
        print("Invalid choice. Exiting.")

main()

