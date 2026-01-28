import requests
import json

def check_detailed_product():
    # Using the .js endpoint which is standard for Shopify frontend
    url = "https://www.arhaus.com/products/kipton-slope-arm-three-piece-corner-sectional.js"
    try:
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code == 200:
            data = r.json()
            print(f"Product: {data.get('title')}")
            # The key is usually 'images' or 'media'
            images = data.get('images', [])
            media = data.get('media', [])
            
            print(f"Images count in detailed view: {len(images)}")
            print(f"Media count in detailed view: {len(media)}")
            
            if len(images) > 0:
                print(f"First image: {images[0]}")
        else:
            print(f"Failed to fetch: {r.status_code}")
            
    except Exception as e:
        print(e)

if __name__ == "__main__":
    check_detailed_product()
