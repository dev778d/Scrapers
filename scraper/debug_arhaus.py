import requests
import json

def check_images():
    url = "https://www.arhaus.com/products.json?limit=1"
    try:
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        data = r.json()
        product = data['products'][0]
        
        print(f"Product: {product['title']}")
        print(f"Image Count: {len(product['images'])}")
        print("First 2 Image Objects:")
        for img in product['images'][:2]:
            print(json.dumps(img, indent=2))
            
    except Exception as e:
        print(e)

if __name__ == "__main__":
    check_images()
