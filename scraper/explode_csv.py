import csv

INPUT_FILE = "interioricons_data.csv"
OUTPUT_FILE = "interioricons_exploded_images.csv"

def explode_csv():
    print(f"Reading {INPUT_FILE}...")
    
    try:
        with open(INPUT_FILE, 'r', encoding='utf-8') as f_in:
            reader = csv.DictReader(f_in)
            fieldnames = reader.fieldnames
            
            # We will replace the plural "Image URLs" column with a singular "Image URL"
            new_fieldnames = [f for f in fieldnames if f != "Image URLs"] + ["Image URL"]
            
            print(f"Writing to {OUTPUT_FILE}...")
            
            with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f_out:
                writer = csv.DictWriter(f_out, fieldnames=new_fieldnames)
                writer.writeheader()
                
                rows_written = 0
                
                for row in reader:
                    # Get the list of images
                    urls_str = row.get("Image URLs", "")
                    if urls_str:
                        urls = urls_str.split(" | ")
                    else:
                        urls = []
                    
                    # Remove the original packed column from the row data
                    del row["Image URLs"]
                    
                    # If there are images, create a row for each one
                    if urls:
                        for url in urls:
                            row["Image URL"] = url.strip()
                            writer.writerow(row)
                            rows_written += 1
                    else:
                        # If no images, still write the product data
                        row["Image URL"] = ""
                        writer.writerow(row)
                        rows_written += 1
                        
        print(f"Success! Created '{OUTPUT_FILE}' with {rows_written} rows.")
        
    except FileNotFoundError:
        print(f"Error: {INPUT_FILE} not found.")

if __name__ == "__main__":
    explode_csv()
