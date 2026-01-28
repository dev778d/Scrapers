import csv
import sys

def explode_file(input_path, output_path):
    print(f"Exploding {input_path} -> {output_path}...")
    
    try:
        with open(input_path, 'r', encoding='utf-8') as f_in:
            reader = csv.DictReader(f_in)
            fieldnames = reader.fieldnames
            
            # Replace plural "Image URLs" with singular "Image URL"
            if "Image URLs" in fieldnames:
                new_fieldnames = [f for f in fieldnames if f != "Image URLs"] + ["Image URL"]
            else:
                # If for some reason it's missing or different
                print(f"Warning: 'Image URLs' column not found in {input_path}")
                return

            with open(output_path, 'w', newline='', encoding='utf-8') as f_out:
                writer = csv.DictWriter(f_out, fieldnames=new_fieldnames)
                writer.writeheader()
                
                rows_written = 0
                
                for row in reader:
                    urls_str = row.get("Image URLs", "")
                    if urls_str:
                        urls = urls_str.split(" | ")
                    else:
                        urls = []
                    
                    if "Image URLs" in row:
                        del row["Image URLs"]
                    
                    if urls:
                        for url in urls:
                            row["Image URL"] = url.strip()
                            writer.writerow(row)
                            rows_written += 1
                    else:
                        row["Image URL"] = ""
                        writer.writerow(row)
                        rows_written += 1
                        
        print(f"Success! Written {rows_written} rows.")
        
    except FileNotFoundError:
        print(f"Error: {input_path} not found.")

if __name__ == "__main__":
    # Process Interior Icons
    explode_file("interioricons_refined.csv", "interioricons_refined_exploded.csv")
    
    # Process Arhaus
    explode_file("arhaus_refined.csv", "arhaus_refined_exploded.csv")
