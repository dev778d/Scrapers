import requests
import csv
import html
import re
import time
import os

BASE_URL = "https://www.arhaus.com/products.json"
OUTPUT_FILE = "arhaus_data.csv"

def clean_html(raw_html):
    """Remove HTML tags and clean up whitespace."""
    if not raw_html:
        return ""
    cleanr = re.compile('<.*?>')
    cleantext = re.sub(cleanr, '', raw_html)
    return html.unescape(cleantext).strip()

def fetch_products():
    all_products = []
    page = 1
    
    print("Starting Arhaus scrape...")
    
    while True:
        print(f"Fetching page {page}...")
        try:
            # Added a proper User-Agent header just in case, as Arhaus might have stricter bot protection
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
            }
            response = requests.get(f"{BASE_URL}?limit=250&page={page}", headers=headers, timeout=15)
            
            if response.status_code == 404:
                print("Reached end of pages (404).")
                break
                
            response.raise_for_status()
            data = response.json()
            
            products = data.get('products', [])
            
            if not products:
                print("No more products found (empty list).")
                break
            
            all_products.extend(products)
            page += 1
            
            # Be nice to the server - Arhaus is a bigger site
            time.sleep(1.5)
            
        except Exception as e:
            print(f"Error fetching page {page}: {e}")
            break
            
    print(f"Total products fetched: {len(all_products)}")
    return all_products

def parse_and_save(products):
    headers = [
        "ID", "Title", "Handle", "Product URL", "Product Type", 
        "Vendor", "Tags", "Published At", "Min Price", "Max Price", 
        "Description", "Image URLs", "Variant SKUs"
    ]
    
    print(f"Writing data to {OUTPUT_FILE}...")
    
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        
        for p in products:
            p_id = p.get('id')
            title = p.get('title')
            handle = p.get('handle')
            product_url = f"https://www.arhaus.com/products/{handle}"
            product_type = p.get('product_type')
            vendor = p.get('vendor')
            tags = ", ".join(p.get('tags', []))
            published_at = p.get('published_at')
            
            # Description cleaning
            body_html = p.get('body_html', "")
            description = clean_html(body_html)
            
            # Variants processing for price range and SKUs
            variants = p.get('variants', [])
            prices = [float(v.get('price', 0)) for v in variants if v.get('price')]
            min_price = min(prices) if prices else 0
            max_price = max(prices) if prices else 0
            
            skus = [v.get('sku', '') for v in variants if v.get('sku')]
            variant_skus = ", ".join(skus)
            
            # Images
            images = [img.get('src') for img in p.get('images', [])]
            image_urls = " | ".join(images)
            
            writer.writerow([
                p_id, title, handle, product_url, product_type, 
                vendor, tags, published_at, min_price, max_price, 
                description, image_urls, variant_skus
            ])
            
    print("Done!")

if __name__ == "__main__":
    products = fetch_products()
    if products:
        parse_and_save(products)
