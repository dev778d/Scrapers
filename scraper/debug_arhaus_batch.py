import requests
import json

def check_images():
    url = "https://www.arhaus.com/products.json?limit=10"
    try:
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        data = r.json()
        
        print(f"{'Product Title':<50} | {'Count'}")
        print("-" * 60)
        
        for p in data['products']:
            print(f"{p['title'][:47]:<50} | {len(p['images'])}")
            
    except Exception as e:
        print(e)

if __name__ == "__main__":
    check_images()
