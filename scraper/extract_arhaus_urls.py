import csv

INPUT_FILE = "arhaus_data.csv"
OUTPUT_FILE = "arhaus_image_urls.txt"

def extract_urls():
    unique_urls = set()
    count = 0
    
    print(f"Reading {INPUT_FILE}...")
    
    try:
        with open(INPUT_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                urls_str = row.get("Image URLs", "")
                if urls_str:
                    urls = urls_str.split(" | ")
                    for url in urls:
                        clean_url = url.strip()
                        if clean_url:
                            # Arhaus images might not have https: prefix
                            if clean_url.startswith("//"):
                                clean_url = "https:" + clean_url
                            unique_urls.add(clean_url)
                            count += 1
                            
        print(f"Found {count} total image references.")
        print(f"Unique images to download: {len(unique_urls)}")
        
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            for url in sorted(unique_urls):
                f.write(url + "\n")
                
        print(f"Successfully saved lists to {OUTPUT_FILE}")
        
    except FileNotFoundError:
        print(f"Error: {INPUT_FILE} not found.")

if __name__ == "__main__":
    extract_urls()
