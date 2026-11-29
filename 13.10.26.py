import urllib.request
from bs4 import BeautifulSoup
import json

def scrape_mobiles(url):

    request = urllib.request.Request(url, headers={
        'User-Agent': (
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
            'AppleWebKit/537.36 (KHTML, like Gecko) '
            'Chrome/131.0.0.0 Safari/537.36'
        )
    })

    response = urllib.request.urlopen(request)

    content = response.read()

    soup = BeautifulSoup(content, 'html.parser')

    # Every phone card has a data-id
    cards = soup.find_all('div', attrs={'data-id': True})

    print(len(cards))

    mobiles = []

    for card in cards:
        image = card.find('img')
        price = card.find('div', class_='hZ3P6w')
        rating = card.find('div', class_='MKiFS6')

        # Skip the card if there is no image
        if image is None:
            continue

        name = image.get('alt')

        if price is not None:
            price_text = price.text
        else:
            price_text = 'Not available'

        if rating is not None:
            rating_text = rating.text
        else:
            rating_text = 'Not available'

        mobile_dict = {
            'name': name,
            'price': price_text,
            'rating': rating_text
        }
        mobiles.append(mobile_dict)

    return mobiles


urls = [
    'https://www.flipkart.com/search?q=mobiles&page=1',
    'https://www.flipkart.com/search?q=mobiles&page=2',
    'https://www.flipkart.com/search?q=mobiles&page=3'
]

all_mobiles = []

for url in urls:
    mobiles = scrape_mobiles(url)
    all_mobiles.extend(mobiles)

with open('mobiles.json', 'w', encoding='utf-8') as json_file:
    json.dump(all_mobiles, json_file, indent=4, ensure_ascii=False)

print(f"Saved {len(all_mobiles)} mobiles to mobiles.json")