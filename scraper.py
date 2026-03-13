# scraper.py
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# Headers to mimic a browser
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/116.0.0.0 Safari/537.36"
}

all_products = []

# Loop through 5 pages
for page in range(1, 6):
    url = f"https://www.myntra.com/personal-care?f=Categories:Lipstick&page={page}"
    print(f"Fetching page {page}...")
    
    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching page {page}: {e}")
        continue

    soup = BeautifulSoup(response.text, 'html.parser')

    # Find product cards
    products = soup.find_all('li', class_='product-base')
    for p in products:
        brand = p.find('h3', class_='product-brand').text.strip() if p.find('h3', class_='product-brand') else ""
        full_name = p.find('h4', class_='product-product').text.strip() if p.find('h4', class_='product-product') else ""
        price = p.find('div', class_='product-price').text.strip() if p.find('div', class_='product-price') else ""
        link = "https://www.myntra.com" + p.find('a')['href'] if p.find('a') else ""
        rating = p.find('span', class_='product-rating').text.strip() if p.find('span', class_='product-rating') else ""
        shade = p.find('h4', class_='product-product').text.strip() if p.find('h4', class_='product-product') else ""
        finish = ""  # Myntra may not provide finish directly
        breadcrumbs = "Home/Personal Care/Lipstick"

        all_products.append({
            'brand': brand,
            'full_name': full_name,
            'shade': shade,
            'finish': finish,
            'price (INR)': price,
            'rating': rating,
            'product_url': link,
            'breadcrumbs': breadcrumbs
        })

    time.sleep(3)  # polite delay to avoid blocking

# Convert to DataFrame and save CSV
df = pd.DataFrame(all_products)
df.to_csv("myntra_lipsticks.csv", index=False)
print("Scraping complete! CSV file saved as 'myntra_lipsticks.csv'.")